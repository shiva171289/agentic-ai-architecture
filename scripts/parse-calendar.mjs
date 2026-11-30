import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const calendarPath = path.join(root, "content", "calendar.md");
const outPath = path.join(root, "site", "src", "data", "calendar.json");

const text = fs.readFileSync(calendarPath, "utf8");
const weeks = [];

for (const line of text.split("\n")) {
  if (!line.startsWith("| w")) continue;
  const parts = line.split("|").map((p) => p.trim());
  if (parts.length < 5) continue;
  const week = parts[1];
  if (!/^w\d{2}$/.test(week)) continue;
  const slug = parts[2];
  weeks.push({
    week,
    slug,
    pattern: parts[3] ?? "",
    level: parts[4] ?? "",
    acmeSummary: parts[5] ?? "",
    mappingFocus: parts[6] ?? "",
    release: parts[7] ?? "",
    id: `${week}-${slug}`,
  });
}

fs.mkdirSync(path.dirname(outPath), { recursive: true });
fs.writeFileSync(outPath, JSON.stringify({ weeks }, null, 2) + "\n");
console.log("wrote", outPath, `(${weeks.length} weeks)`);