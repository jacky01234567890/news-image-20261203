// main.ts — entry program for the news-image-20261203 bounty.
//
// The day's front page is drawn ahead of time by tools/make_image.py and
// shipped in this repository as entry.png. All this program does is copy
// that image to the output path the grader expects, so the run is fully
// deterministic: the same bytes go in, the same bytes come out, every time.
//
// Output location: the MAKEFUN_OUTPUT_DIR environment variable when it is
// set, otherwise the standard /output directory. The file is always named
// entry.png, as the competition requires.

import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// The image sits next to this file at the repository root.
const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

// Where the grader wants the image.
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));
