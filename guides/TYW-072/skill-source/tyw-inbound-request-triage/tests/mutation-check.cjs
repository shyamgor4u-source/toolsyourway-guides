'use strict';
// Injects deliberate bugs into a temp copy of the helper and checks the test suite notices each one.
// Run: node tests/mutation-check.cjs   (exit 0 = every mutant was killed)
const fs = require('node:fs'), path = require('node:path'), os = require('node:os'), cp = require('node:child_process');
const root = path.join(__dirname, '..');
const muts = [
  ['robot flag may hide a sensitive topic', 'if (isAuto && sens.length) {', 'if (false) {'],
  ['card check ignores Luhn doubling', 'if (alt) { n *= 2; if (n > 9) n -= 9; }', 'if (alt) { n *= 2; }'],
  ['duplicate threshold impossible', 'sim >= 0.8', 'sim >= 2'],
  ['calendar clock disabled', "clock === 'calendar' ? receivedMs", "clock === 'calendar' && false ? receivedMs"],
  ['weekends treated as open days', 'if (!days.has(L.getUTCDay())) { t = nextDay; continue; }', ''],
  ['urgent/chaser bump disabled', 'PRIORITY_ORDER[priority] > 2) {\n    if (urgent)', 'PRIORITY_ORDER[priority] > 9) {\n    if (urgent)'],
  ['injection detection off', 'inj = pb.injection_patterns.filter', 'inj = [].filter'],
  ['keyword word-boundaries removed', "'(^|[^a-z0-9])' + esc(k)", "'(' + esc(k)"],
  ['lint no longer catches "refund"', 'refund\\w*|reimburs', 'reimburs'],
  ['mixed-signal guard off', "needs_human.push('mixed_signals_more_urgent_category')", "void 0"],
  ['non-English guard off', "flags.push('possibly_not_english')", "void 0"],
  ['lint no longer catches "passed it to"', "problems.push('claims the message was passed/assigned to a team, which has not happened')", "void 0"],
  ['duplicate not placed under its original', "results.splice(i + 1, 0, d)", "results.push(d)"],
  ['double-charge detector off', "if (fr && !sens.some((x) => x.rule.id === 'fraud_dispute'))", "if (false)"]
];
let survived = 0;
for (const [label, from, to] of muts) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'mut-'));
  for (const d of ['scripts', 'tests', 'references']) fs.cpSync(path.join(root, d), path.join(dir, d), { recursive: true });
  const f = path.join(dir, 'scripts', 'triage.cjs'); const src = fs.readFileSync(f, 'utf8');
  if (!src.includes(from)) { console.log('NOT APPLIED  ' + label); survived++; continue; }
  fs.writeFileSync(f, src.replace(from, () => to));
  const r = cp.spawnSync(process.execPath, [path.join(dir, 'tests', 'run-tests.cjs')], { encoding: 'utf8' });
  const failing = (r.stdout.match(/^FAIL/gm) || []).length;
  if (r.status === 0) { survived++; console.log('SURVIVED     ' + label); } else console.log('killed (' + failing + ' failing)  ' + label);
}
console.log('\n' + (muts.length - survived) + '/' + muts.length + ' mutants killed'); process.exit(survived ? 1 : 0);
