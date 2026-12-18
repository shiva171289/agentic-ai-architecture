import fs from "node:fs";
import path from "node:path";
import { execSync } from "node:child_process";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const siteDir = path.join(root, "site");
const patternsDir = path.join(root, "patterns");
const diagramsPublic = path.join(siteDir, "public", "diagrams");
const ogPublic = path.join(siteDir, "public", "og");

fs.mkdirSync(diagramsPublic, { recursive: true });
fs.mkdirSync(ogPublic, { recursive: true });

const mmdc = path.join(
  siteDir,
  "node_modules",
  ".bin",
  process.platform === "win32" ? "mmdc.cmd" : "mmdc",
);
const puppeteerConfigFile = path.join(siteDir, "mmdc-puppeteer.json");
const mmdcPuppeteerFlag = fs.existsSync(puppeteerConfigFile)
  ? `-p "${puppeteerConfigFile}" `
  : "";

function mmdcEnv() {
  const env = { ...process.env };
  try {
    const require = createRequire(path.join(siteDir, "package.json"));
    const puppeteer = require("puppeteer");
    const executablePath = puppeteer.executablePath();
    if (fs.existsSync(executablePath)) {
      env.PUPPETEER_EXECUTABLE_PATH = executablePath;
    }
  } catch {
    // puppeteer not installed or browser not downloaded yet
  }
  return env;
}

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

const renderEnv = mmdcEnv();
let rendered = 0;
let expected = 0;
let loggedMmdcError = false;

for (const dir of fs.readdirSync(patternsDir, { withFileTypes: true })) {
  if (!dir.isDirectory() || !dir.name.startsWith("w")) continue;
  const mmdPath = path.join(patternsDir, dir.name, "diagram.mmd");
  if (!fs.existsSync(mmdPath)) continue;
  expected += 1;

  const full = fs.readFileSync(mmdPath, "utf8");
  const logical = extractLogicalMermaid(full);
  const tmpMmd = path.join(diagramsPublic, `${dir.name}.mmd`);
  fs.writeFileSync(tmpMmd, logical);

  const outSvg = path.join(diagramsPublic, `${dir.name}.svg`);
  if (fs.existsSync(mmdc)) {
    try {
      execSync(
        `"${mmdc}" ${mmdcPuppeteerFlag}-i "${tmpMmd}" -o "${outSvg}" -b transparent`,
        {
        stdio: "pipe",
        cwd: siteDir,
        env: renderEnv,
      },
      );
      rendered += 1;
    } catch (e) {
      console.warn("mmdc failed for", dir.name, e.message?.split("\n")[0]);
      if (!loggedMmdcError && e.stderr) {
        loggedMmdcError = true;
        const detail = e.stderr.toString().trim();
        if (detail) console.warn("mmdc stderr (first failure):\n", detail);
      }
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

console.log(`diagrams: ${rendered}/${expected} SVG(s) in ${diagramsPublic}`);

if (expected > 0 && rendered < expected && process.env.CI) {
  console.error(
    "diagram render incomplete — run `npm run install:diagram-browser` in site/ (Chrome for mmdc)",
  );
  process.exit(1);
}