// Entry program for news-image-20261127 (Node standard library only).
// Validates the bundled entry.png, then copies it to the output directory:
// MAKEFUN_OUTPUT_DIR when set, otherwise /output (the grader's mount).
// Run locally: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const MAX_BYTES = 1024 * 1024;
const MAX_SIDE = 1024;

const sourcePath = fileURLToPath(new URL('./entry.png', import.meta.url));
const bytes = readFileSync(sourcePath);

if (bytes.length === 0 || bytes.length > MAX_BYTES) {
  throw new Error(`entry.png must be between 1 and ${MAX_BYTES} bytes, got ${bytes.length}`);
}

const PNG_SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
for (let i = 0; i < PNG_SIGNATURE.length; i++) {
  if (bytes[i] !== PNG_SIGNATURE[i]) {
    throw new Error('entry.png does not start with the PNG signature');
  }
}

// IHDR is the first chunk: length (4) + type (4) after the signature,
// then width and height as big-endian uint32.
const ihdrType = bytes.toString('ascii', 12, 16);
if (ihdrType !== 'IHDR') {
  throw new Error(`first PNG chunk must be IHDR, got ${ihdrType}`);
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width === 0 || height === 0 || width > MAX_SIDE || height > MAX_SIDE) {
  throw new Error(`entry.png is ${width}x${height}; each side must be 1..${MAX_SIDE}`);
}

// A whole PNG ends with the IEND chunk: its 12-byte tail holds the type.
const tail = bytes.subarray(bytes.length - 12);
if (tail.toString('ascii', 4, 8) !== 'IEND') {
  throw new Error('entry.png does not end with an IEND chunk; the file looks truncated');
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
const outPath = join(outDir, 'entry.png');
copyFileSync(sourcePath, outPath);

const written = statSync(outPath).size;
if (written !== bytes.length) {
  throw new Error(`copied ${written} bytes but the source holds ${bytes.length}`);
}
console.log(`entry.png (${width}x${height}, ${bytes.length} bytes) -> ${outPath}`);
