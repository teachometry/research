#!/usr/bin/env node
// Check the claims table of a study folder against its reports and its published data.
//
//   node check-claims.mjs --study <study folder>
//
// 1. claims.csv has the expected columns, IDs C-01, C-02 … in order, and known statuses.
// 2. Every claim ID cited in report.en.md or report.zh-CN.md is in the table, and every row is cited in both.
// 3. Every evidence entry is a reply ID in data/replies.json or a file listed in SHA256SUMS.
// 4. Every relative link in the two reports points to a file listed in SHA256SUMS.
// 5. Every "fact" row has a command; every command runs in the study folder and prints exactly its expect value.
// The command runs through the shell, so run this only on a study folder you trust, as you would its verify.mjs.
import { readFileSync, existsSync } from "node:fs";
import { join, resolve, dirname, normalize } from "node:path";
import { execSync } from "node:child_process";

const arg = (name) => { const i = process.argv.indexOf(name); return i > 0 ? process.argv[i + 1] : undefined; };
const STUDY = arg("--study");
if (!STUDY) { console.error("usage: node check-claims.mjs --study <study folder>"); process.exit(2); }
const study = resolve(STUDY);
const read = (p) => readFileSync(join(study, p), "utf8");

function parseCsv(text) {
  const rows = []; let row = [], field = "", quoted = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (quoted) {
      if (c === '"' && text[i + 1] === '"') { field += '"'; i++; }
      else if (c === '"') quoted = false;
      else field += c;
    } else if (c === '"') quoted = true;
    else if (c === ",") { row.push(field); field = ""; }
    else if (c === "\n") { row.push(field); rows.push(row); row = []; field = ""; }
    else if (c !== "\r") field += c;
  }
  if (field !== "" || row.length) { row.push(field); rows.push(row); }
  return rows;
}

const COLUMNS = ["id", "status", "status_zh", "level", "claim_en", "claim_zh", "evidence", "reproduce", "expect"];
const STATUS = { fact: "已核实事实", observation: "观察", speculation: "推测", hypothesis: "假设", unknown: "未知", withdrawn: "已撤回" };
const REPLY = /^(CA|CS|GA|GG|LA|LB)-[1-5]-[1-3]$/u;

const results = [];
const check = (name, problems) => { results.push([name, problems]); };

const [header, ...body] = parseCsv(read("report/claims.csv"));
const rows = body.map((cells) => Object.fromEntries(COLUMNS.map((c, i) => [c, cells[i] ?? ""])));
{
  const p = [];
  if (header.join(",") !== COLUMNS.join(",")) p.push(`columns are ${header.join(",")}`);
  rows.forEach((r, i) => {
    const want = `C-${String(i + 1).padStart(2, "0")}`;
    if (r.id !== want) p.push(`row ${i + 1} has ID ${r.id}, expected ${want}`);
    if (STATUS[r.status] === undefined) p.push(`${r.id}: unknown status ${r.status}`);
    else if (STATUS[r.status] !== r.status_zh) p.push(`${r.id}: status_zh ${r.status_zh} does not match ${r.status}`);
    if (!r.claim_en || !r.claim_zh || !r.evidence || !r.level) p.push(`${r.id}: empty claim, evidence or level`);
  });
  check(`table: ${rows.length} claims, IDs in order, statuses known`, p);
}

const reports = { en: read("report/report.en.md"), zh: read("report/report.zh-CN.md") };
{
  const ids = new Set(rows.map((r) => r.id)), p = [];
  for (const [lang, text] of Object.entries(reports)) {
    const cited = new Set([...text.matchAll(/\[(C-\d{2})\]/gu)].map((m) => m[1]));
    for (const c of cited) if (!ids.has(c)) p.push(`${lang} cites ${c}, which the table lacks`);
    for (const id of ids) if (!cited.has(id) && rows.find((r) => r.id === id).status !== "withdrawn") p.push(`${lang} never cites ${id}`);
  }
  check("reports: every cited claim is in the table, and every claim is cited in both languages", p);
}

const listed = new Set(read("SHA256SUMS").split("\n").filter(Boolean).map((l) => l.replace(/^[0-9a-f]{64} [ *]/u, "")));
const replies = new Set(JSON.parse(read("data/replies.json")).replies.map((r) => r.id));
{
  const p = [];
  for (const r of rows) for (const e of r.evidence.split(";").map((s) => s.trim()).filter(Boolean)) {
    if (REPLY.test(e)) { if (!replies.has(e)) p.push(`${r.id}: no reply ${e}`); }
    else if (!listed.has(e)) p.push(`${r.id}: ${e} is not a file of this study`);
  }
  check("evidence: every reply ID exists and every file is listed in SHA256SUMS", p);
}

{
  const p = [];
  for (const [lang, text] of Object.entries(reports)) {
    for (const m of text.matchAll(/\]\(([^)\s]+)\)/gu)) {
      const target = m[1].split("#")[0];
      if (/^[a-z]+:/iu.test(target) || target === "") continue;
      const path = normalize(join("report", decodeURIComponent(target))).replaceAll("\\", "/");
      if (!listed.has(path) && !existsSync(join(study, path))) p.push(`${lang}: link ${m[1]} → ${path} not found`);
      else if (!listed.has(path)) p.push(`${lang}: link ${m[1]} → ${path} exists but is not in SHA256SUMS`);
    }
  }
  check("links: every relative link in the reports points to a file of this study", p);
}

{
  const p = []; let ran = 0;
  for (const r of rows) {
    if (r.status === "fact" && !(r.reproduce && r.expect)) p.push(`${r.id}: a verified fact needs a command and an expected output`);
    if (!r.reproduce) continue;
    let out;
    try { out = execSync(r.reproduce, { cwd: study, encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] }).trim(); ran++; }
    catch (error) { p.push(`${r.id}: command failed: ${String(error.stderr ?? error.message).trim().split("\n")[0]}`); continue; }
    if (out !== r.expect) p.push(`${r.id}: printed ${JSON.stringify(out)}, the table expects ${JSON.stringify(r.expect)}`);
  }
  check(`commands: ${ran} run in the study folder, each prints its expected output`, p);
}

let failed = 0;
for (const [name, problems] of results) {
  console.log(`${problems.length ? "FAIL" : "PASS"}  ${name}`);
  for (const q of problems.slice(0, 20)) console.log(`      ${q}`);
  if (problems.length) failed++;
}
console.log(failed ? `${failed} of ${results.length} checks failed.` : `All ${results.length} checks passed.`);
process.exit(failed ? 1 : 0);
