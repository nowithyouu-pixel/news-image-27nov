import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const out = process.env.MAKEFUN_OUTPUT_DIR || "out";
mkdirSync(out, { recursive: true });
// Resolve entry.png beside this file, not beside the working directory:
// the grader runs `node /bot/main.ts` with cwd=/, so a bare relative
// path does not find it (ENOENT -> exit 1 in round 1).
copyFileSync(new URL("./entry.png", import.meta.url), join(out, "entry.png"));
