// Entry for make.fun news-image-20261205 (Node 22, standard library only).
// The image beside this file sums up Saturday 5 December 2026; the program
// copies it byte for byte to /output/entry.png, where the gate and the
// judge read it. Locally, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const source = new URL("./entry.png", import.meta.url);
const target = join(process.env.MAKEFUN_OUTPUT_DIR ?? "/output", "entry.png");

copyFileSync(source, target);

const bytes = statSync(source).size;
if (bytes > 1048576) {
  console.error(`entry.png is ${bytes} bytes, over the 1048576 byte cap`);
}
const head = readFileSync(source).subarray(0, 8);
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!pngMagic.every((b, i) => head[i] === b)) {
  console.error("entry.png does not start with the PNG signature");
}
