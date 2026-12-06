// news-image-20261206 v3 — entrypoint.
// Copies the committed entry.png (drawn by draw.py, PIL + DejaVu, no
// photos, no network, no clock) to the grader's output directory and
// verifies the copy landed whole (same size + same sha256).
// Deterministic: two runs write byte-identical output.
import { copyFileSync, statSync, readFileSync, mkdirSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.argv[2] || process.env.OUTPUT_DIR || "/output";
const dst = join(outDir, "entry.png");

function sha256(path) {
  return createHash("sha256").update(readFileSync(path)).digest("hex");
}

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);

const a = statSync(src);
const b = statSync(dst);
if (a.size !== b.size) {
  throw new Error(`size mismatch: ${a.size} vs ${b.size}`);
}
const ha = sha256(src);
const hb = sha256(dst);
if (ha !== hb) {
  throw new Error(`sha256 mismatch: ${ha} vs ${hb}`);
}
console.log(`entry.png -> ${dst} (${b.size} bytes, sha256 ${hb})`);
