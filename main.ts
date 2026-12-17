import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { isAbsolute, join } from "node:path";

const line =
  "My barber said 'trust me, shorter is younger'; I spent six months looking like a thumb in a custody hearing.";

const newline = String.fromCharCode(10);
if (line.length < 1 || line.length > 140) {
  throw new Error("entry must be 1 to 140 characters, got " + line.length);
}
if (line.includes(newline) || line.trim() !== line) {
  throw new Error("entry must be one trimmed line");
}

const botDir = process.env.MAKEFUN_BOT_DIR || process.cwd();
const rawOut = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const outDir = isAbsolute(rawOut) ? rawOut : join(botDir, rawOut);

mkdirSync(outDir, { recursive: true });
const outPath = join(outDir, "entry.txt");
writeFileSync(outPath, line + newline, "utf8");

const readBack = readFileSync(outPath, "utf8");
if (readBack !== line + newline) {
  throw new Error("read-back mismatch");
}
console.log("entry.txt written:", line.length, "chars");
console.log(line);
