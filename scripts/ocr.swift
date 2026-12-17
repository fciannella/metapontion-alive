// Text recognition for scanned book pages, using the macOS Vision framework.
// Recognises German, English and Italian, finds the text columns of each page
// from the left edges of the lines, and writes the columns one after another.
// Built and driven by scripts/ocr_pdf.sh.
//
import Foundation
import Vision
import AppKit

// usage: ocr <out_dir> <image>...
let args = CommandLine.arguments
guard args.count >= 3 else { fputs("usage: ocr <out_dir> <image>...\n", stderr); exit(2) }
let outDir = args[1]
for path in args[2...] {
    let url = URL(fileURLWithPath: path)
    guard let img = NSImage(contentsOf: url),
          let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else {
        fputs("cannot read \(path)\n", stderr); continue
    }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.recognitionLanguages = ["de-DE", "en-US", "it-IT"]
    req.usesLanguageCorrection = true
    let handler = VNImageRequestHandler(cgImage: cg, options: [:])
    do { try handler.perform([req]) } catch { fputs("ocr failed \(path): \(error)\n", stderr); continue }
    var lines: [(CGFloat, CGFloat, String)] = []
    for obs in req.results ?? [] {
        if let c = obs.topCandidates(1).first {
            lines.append((obs.boundingBox.minX, obs.boundingBox.maxY, c.string))
        }
    }
    // find column starts from the histogram of line left edges
    var hist = [Int](repeating: 0, count: 101)
    for l in lines { hist[min(100, max(0, Int(l.0 * 100)))] += 1 }
    let need = max(4, lines.count / 12)
    var starts: [CGFloat] = []
    var i = 0
    while i <= 100 {
        let c = hist[i] + (i < 100 ? hist[i + 1] : 0)
        if c >= need {
            if let last = starts.last, CGFloat(i) / 100 - last < 0.12 { } else { starts.append(CGFloat(i) / 100) }
            i += 2
        } else { i += 1 }
    }
    if starts.isEmpty { starts = [0] }
    var cols = [[(CGFloat, CGFloat, String)]](repeating: [], count: starts.count)
    for l in lines {
        var k = 0
        for (j, st) in starts.enumerated() where l.0 + 0.015 >= st { k = j }
        cols[k].append(l)
    }
    var parts: [String] = []
    for (j, col) in cols.enumerated() {
        parts.append("----- column \(j + 1) -----")
        parts.append(contentsOf: col.sorted { $0.1 > $1.1 }.map { $0.2 })
    }
    let text = parts.joined(separator: "\n")
    let name = url.deletingPathExtension().lastPathComponent + ".txt"
    try? text.write(toFile: outDir + "/" + name, atomically: true, encoding: .utf8)
}
