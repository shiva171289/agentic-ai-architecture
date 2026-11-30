import fs from "node:fs";
import path from "node:path";
import { execSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const patternsDir = path.join(root, "patterns");
const diagramsPublic = path.join(root, "site", "public", "diagrams");
const ogPublic = path.join(root, "site", "public", "og");

fs.mkdirSync(diagramsPublic, { recursive: true });
fs.mkdirSync(ogPublic, { recursive: true });

const mmdc = path.join(
  root,
  "site",
  "node_modules",
  ".bin",
  process.platform === "win32" ? "mmdc.cmd" : "mmdc",
);

function extractLogicalMermaid(full) {
  const lines = [];
  for (const line of full.split("\n")) {
    if (line.trimStart().startsWith("%%")) continue;
    lines.push(line);
  }
  return lines.join("\n").trim();
}

function writeOgThumb(weekId, title) {
  const safeTitle = title.replace(/[<>&"]/g, "");
  const svg = `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
  <rect width="1200" height="630" fill="#0f172a"/>
  <text x="60" y="120" fill="#c15f3c" font-family="Segoe UI, system-ui, sans-serif" font-size="28" font-weight="600">${weekId.toUpperCase()}</text>
  <text x="60" y="200" fill="#f8fafc" font-family="Segoe UI, system-ui, sans-serif" font-size="42" font-weight="700">${safeTitle.slice(0, 72)}</text>
  <text x="60" y="260" fill="#94a3b8" font-family="Segoe UI, system-ui, sans-serif" font-size="24">Agentic AI Architecture · Enterprise patterns</text>
  <rect x="60" y="320" width="1080" height="260" rx="12" fill="#1e293b" stroke="#334155"/>
  <text x="90" y="460" fill="#64748b" font-family="Segoe UI, system-ui, sans-serif" font-size="22">Architecture diagram — see full lesson</text>
</svg>`;
  fs.writeFileSync(path.join(ogPublic, `${weekId}.svg`), svg);
}

let rendered = 0;
for (const dir of fs.readdirSync(patternsDir, { withFileTypes: true })) {
  if (!dir.isDirectory() || !dir.name.startsWith("w")) continue;
  const mmdPath = path.join(patternsDir, dir.name, "diagram.mmd");
  if (!fs.existsSync(mmdPath)) continue;

  const full = fs.readFileSync(mmdPath, "utf8");
  const logical = extractLogicalMermaid(full);
  const tmpMmd = path.join(diagramsPublic, `${dir.name}.mmd`);
  fs.writeFileSync(tmpMmd, logical);

  const outSvg = path.join(diagramsPublic, `${dir.name}.svg`);
  if (fs.existsSync(mmdc)) {
    try {
      execSync(`"${mmdc}" -i "${tmpMmd}" -o "${outSvg}" -b transparent`, {
        stdio: "pipe",
        cwd: root,
      });
      rendered += 1;
    } catch (e) {
      console.warn("mmdc failed for", dir.name, e.message?.slice(0, 120));
    }
  } else {
    console.warn("mmdc not found; skip SVG for", dir.name);
  }

  const blogPath = path.join(patternsDir, dir.name, "blog.md");
  let title = dir.name;
  if (fs.existsSync(blogPath)) {
    const fm = fs.readFileSync(blogPath, "utf8").match(/^title:\s*"(.*)"/m);
    if (fm) title = fm[1];
  }
  const weekId = dir.name.split("-")[0];
  writeOgThumb(weekId, title);
}

console.log(`diagrams: ${rendered} SVG(s) in ${diagramsPublic}`);