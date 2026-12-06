// Sunday 6 December 2026 — The World in One Day (news-image-20261206 v2).
//
// The front page itself is drawn by the builder (draw.py, PIL + DejaVu)
// and committed as entry.png next to this file. This program only ferries
// that committed image to the grader's output directory, so two runs of
// it write byte-identical output: no clock, no network, no randomness,
// no news content lives in this file.
//
// Local check: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = dirname(fileURLToPath(import.meta.url));
const DEST_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const SOURCE_PATH = join(ROOT, "entry.png");
const DEST_PATH = join(DEST_DIR, "entry.png");

const MAX_BYTES = 1024 * 1024;
const MAX_SIDE = 1024;
const PNG_SIG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

function kindOf(buf: Buffer): "png" | "jpeg" | "other" {
  if (PNG_SIG.every((b, i) => buf[i] === b)) return "png";
  if (buf[0] === 0xff && buf[1] === 0xd8 && buf[2] === 0xff) return "jpeg";
  return "other";
}

function pngDims(buf: Buffer): [number, number] | null {
  if (buf.length < 24) return null;
  return [buf.readUInt32BE(16), buf.readUInt32BE(20)];
}

// Returns every problem found; empty means the image passes the gates.
function problemsWith(buf: Buffer): string[] {
  const found: string[] = [];
  if (buf.length > MAX_BYTES) {
    found.push(`entry.png is ${buf.length} bytes, over the ${MAX_BYTES} limit`);
  }
  const kind = kindOf(buf);
  if (kind === "other") {
    found.push("entry.png is neither PNG nor JPEG");
    return found;
  }
  if (kind === "png") {
    const dims = pngDims(buf);
    if (dims && (dims[0] > MAX_SIDE || dims[1] > MAX_SIDE)) {
      found.push(`entry.png is ${dims[0]}x${dims[1]}, over ${MAX_SIDE}x${MAX_SIDE}`);
    }
  }
  return found;
}

if (!existsSync(SOURCE_PATH)) {
  throw new Error(`missing ${SOURCE_PATH}: run draw.py first`);
}
const payload = readFileSync(SOURCE_PATH);
for (const problem of problemsWith(payload)) {
  console.error(`gate: ${problem}`);
}
mkdirSync(DEST_DIR, { recursive: true });
writeFileSync(DEST_PATH, payload);

// Two grader runs must produce the same bytes, so read the copy back
// and refuse to finish quietly on a torn write.
const landed = readFileSync(DEST_PATH);
if (!landed.equals(payload)) {
  throw new Error("copy mismatch: entry.png did not land whole");
}
console.log(`wrote ${DEST_PATH} (${payload.length} bytes)`);
