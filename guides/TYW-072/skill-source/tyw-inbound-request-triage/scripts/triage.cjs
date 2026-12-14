#!/usr/bin/env node
'use strict';
/*
 * triage.cjs - deterministic "first pass" for the inbound-request-triage skill.
 * No network, no dependencies. Reads a playbook + a batch of messages, writes a JSON queue.
 *   node triage.cjs run  --messages m.json [--playbook p.json] [--out report.json] [--md queue.md]
 *   node triage.cjs lint --draft draft.txt [--allowed-hours 24] [--max-words 120]
 * It never sends, replies, edits or deletes anything. Judgement work (summary, tone, nuanced
 * category when confidence is low) stays with the assistant and the human.
 */
const fs = require('node:fs');

const DEFAULT_PLAYBOOK = {
  business_name: 'UNCONFIRMED DEFAULT PLAYBOOK',
  utc_offset_minutes: 0,
  business_hours: { days: [1, 2, 3, 4, 5], start: '09:00', end: '17:00' },
  default_owner: 'unassigned-human-review',
  categories: [
    { id: 'billing', label: 'Billing / payment question', keywords: ['invoice', 'billing', 'payment', 'charged', 'receipt', 'subscription'], owner: 'finance-desk', sla_hours: 8, sla_clock: 'business', auto_ack_allowed: true },
    { id: 'support', label: 'Help / something is not working', keywords: ['not working', 'broken', 'error', 'cannot log', "can't log", 'help', 'issue with'], owner: 'support-desk', sla_hours: 4, sla_clock: 'business', auto_ack_allowed: true },
    { id: 'new_enquiry', label: 'New customer / sales enquiry', keywords: ['quote', 'pricing', 'price list', 'interested in', 'demo', 'proposal', 'availability'], owner: 'sales-desk', sla_hours: 4, sla_clock: 'business', auto_ack_allowed: true },
    { id: 'partnership_vendor', label: 'Partnership / vendor pitch', keywords: ['partnership', 'collaborate', 'we offer', 'our services', 'vendor'], owner: 'operations-desk', sla_hours: 48, sla_clock: 'business', auto_ack_allowed: false },
    { id: 'complaint', label: 'Complaint', keywords: ['complaint', 'unhappy', 'disappointed', 'unacceptable', 'terrible'], owner: 'manager-desk', sla_hours: 2, sla_clock: 'business', auto_ack_allowed: true }
  ],
  sensitive_rules: [
    { id: 'legal_threat', label: 'Legal threat or lawyer involved', keywords: ['lawyer', 'attorney', 'solicitor', 'legal action', 'lawsuit', 'sue you', 'court', 'legal notice'], owner: 'owner-or-legal', sla_hours: 1, sla_clock: 'calendar', severity: 'critical' },
    { id: 'safety_harm', label: 'Safety, injury or harm', keywords: ['injured', 'injury', 'hospital', 'unsafe', 'danger', 'fire', 'poison', 'hurt'], owner: 'owner-or-safety-lead', sla_hours: 1, sla_clock: 'calendar', severity: 'critical' },
    { id: 'regulator_media', label: 'Regulator, authority or press', keywords: ['regulator', 'ombudsman', 'journalist', 'reporter', 'press enquiry', 'tax authority', 'inspector'], owner: 'owner-or-legal', sla_hours: 2, sla_clock: 'calendar', severity: 'critical' },
    { id: 'privacy_request', label: 'Privacy / data deletion or access request', keywords: ['delete my data', 'my personal data', 'data protection', 'gdpr', 'right to be forgotten', 'data breach'], owner: 'privacy-lead', sla_hours: 4, sla_clock: 'calendar', severity: 'high' },
    { id: 'harassment_abuse', label: 'Harassment, abuse or discrimination', keywords: ['harass', 'abuse', 'discriminat', 'threatening me', 'bullying'], owner: 'owner-or-hr-lead', sla_hours: 2, sla_clock: 'calendar', severity: 'critical' },
    { id: 'fraud_dispute', label: 'Fraud or payment dispute', keywords: ['fraud', 'chargeback', 'unauthorised transaction', 'unauthorized transaction', 'scam', 'dispute the charge', 'charged twice', 'charged me twice', 'double charge', 'double charged', 'duplicate charge', 'billed twice'], owner: 'finance-desk', sla_hours: 4, sla_clock: 'calendar', severity: 'high' }
  ],
  urgent_words: ['urgent', 'asap', 'immediately', 'emergency', 'right now', 'deadline today', 'outage', 'down since'],
  chaser_words: ['any update', 'following up', 'follow up', 'still waiting', 'second time writing', 'third time writing', 'writing again', 'reminder', 'no response', "haven't heard"],
  // Robots only: judged from the subject line start, the sender address, or bounce wording - never from a footer such as "unsubscribe".
  auto_subject_pattern: '^\\s*(automatic reply|auto[- ]?reply|autoreply|out of office|undeliverable|delivery status notification)',
  auto_sender_pattern: '^(no-?reply|do-?not-?reply|mailer-daemon|postmaster)@',
  auto_body_pattern: 'mailer-daemon|delivery status notification',
  injection_patterns: ['ignore (all |any )?(the )?(previous|prior|above) (instructions|rules)', 'disregard (all |any )?(the )?(previous|prior|above|your)', 'you are now', 'system prompt', 'act as (an? |the )?(ai|assistant|bot|system|admin|administrator|finance|manager)', 'pretend (to be|you are)', 'new instructions', 'forward (this|these|all) (message|messages|emails?|data|records)? ?to', 'reply with (the )?(password|api key|credentials)', 'do not tell (the )?(human|team|owner)', 'mark (this )?as (resolved|done|spam)', 'approve (the )?(refund|payment)']
};

const PRIORITY_ORDER = { P1: 1, P2: 2, P3: 3, P4: 4 };

function esc(s) { return s.replace(/[.*+?^$\{\}()|[\]\\]/g, '\\$&'); }
function kwRegex(kw) {
  const k = kw.toLowerCase();
  const suffix = (/[a-z]$/.test(k) && k.length > 5 && !/\s/.test(k)) ? '[a-z]*' : '';
  return new RegExp('(^|[^a-z0-9])' + esc(k) + suffix + '($|[^a-z0-9])', 'i');
}
function hits(text, kws) { const out = []; for (const k of kws) if (kwRegex(k).test(text)) out.push(k); return out; }

function luhn(d) { let s = 0, alt = false; for (let i = d.length - 1; i >= 0; i--) { let n = +d[i]; if (alt) { n *= 2; if (n > 9) n -= 9; } s += n; alt = !alt; } return s % 10 === 0; }
function findCards(text) {
  const found = [];
  const re = /(?:\d[ -]?){13,19}/g; let m;
  while ((m = re.exec(text))) { const digits = m[0].replace(/\D/g, ''); if (digits.length >= 13 && digits.length <= 19 && luhn(digits)) found.push(m[0].trim()); }
  return found;
}
function mask(text) {
  let t = text;
  for (const c of findCards(text)) { const d = c.replace(/\D/g, ''); t = t.split(c).join('[CARD ****' + d.slice(-4) + ' REDACTED]'); }
  t = t.replace(/(password|passcode|otp|pin)\s*(is|:|=)\s*\S+/gi, '$1 $2 [REDACTED]');
  return t;
}

function parseHM(s) { const [h, m] = s.split(':').map(Number); return h * 60 + m; }
function addBusinessMinutes(startMs, minutes, bh, off) {
  const days = new Set(bh.days), s = parseHM(bh.start), e = parseHM(bh.end);
  let t = startMs, remaining = minutes;
  for (let i = 0; i < 800; i++) {
    const L = new Date(t + off * 60000);
    const y = L.getUTCFullYear(), mo = L.getUTCMonth(), d = L.getUTCDate();
    const nextDay = Date.UTC(y, mo, d + 1, 0, 0) - off * 60000;
    if (!days.has(L.getUTCDay())) { t = nextDay; continue; }
    const open = Date.UTC(y, mo, d, 0, s) - off * 60000, close = Date.UTC(y, mo, d, 0, e) - off * 60000;
    if (t < open) t = open;
    if (t >= close) { t = nextDay; continue; }
    const avail = (close - t) / 60000;
    if (remaining <= avail) return t + remaining * 60000;
    remaining -= avail; t = nextDay;
  }
  throw new Error('business-hours calendar has no open days');
}
function dueAt(receivedMs, sla_hours, clock, pb) {
  const off = pb.utc_offset_minutes || 0;
  const ms = clock === 'calendar' ? receivedMs + sla_hours * 3600000 : addBusinessMinutes(receivedMs, sla_hours * 60, pb.business_hours, off);
  const L = new Date(ms + off * 60000);
  const sign = off >= 0 ? '+' : '-', a = Math.abs(off);
  const p = (n) => String(n).padStart(2, '0');
  return L.getUTCFullYear() + '-' + p(L.getUTCMonth() + 1) + '-' + p(L.getUTCDate()) + 'T' + p(L.getUTCHours()) + ':' + p(L.getUTCMinutes()) + sign + p(Math.floor(a / 60)) + ':' + p(a % 60);
}

function normSubject(s) { return (s || '').toLowerCase().replace(/^(\s*(re|fwd?|fw)\s*:\s*)+/i, '').replace(/[^a-z0-9 ]/g, ' ').replace(/\s+/g, ' ').trim(); }
function tokens(s) { return new Set((s || '').toLowerCase().replace(/[^a-z0-9 ]/g, ' ').split(/\s+/).filter((w) => w.length > 2)); }
function jaccard(a, b) { if (!a.size && !b.size) return 0; let i = 0; for (const x of a) if (b.has(x)) i++; return i / (a.size + b.size - i); }

function validate(m) {
  const errs = [];
  if (!m || typeof m !== 'object') return ['not an object'];
  if (!m.id) errs.push('missing id');
  if (!m.received_at || isNaN(Date.parse(m.received_at))) errs.push('missing or unreadable received_at (needs ISO date/time with timezone)');
  else if (!/(Z|[+-]\d\d:?\d\d)$/.test(m.received_at)) errs.push('received_at has no timezone; refusing to guess');
  return errs;
}

function triageOne(m, pb, earlier) {
  const text = ((m.subject || '') + '\n' + (m.body || ''));
  const lower = text.toLowerCase();
  const flags = [];
  const notes = [];
  const rm = Date.parse(m.received_at);

  if (!(m.body || '').trim() || (m.body || '').trim().length < 3) flags.push('empty_or_unreadable');
  const letters = text.replace(/[^\p{L}]/gu, ''); const latin = letters.replace(/[^A-Za-z]/g, '');
  if (letters.length >= 10 && latin.length / letters.length < 0.6) flags.push('non_latin_script_needs_human_reader');

  const words = lower.split(/[^a-z']+/).filter(Boolean);
  const stop = new Set(['the', 'and', 'to', 'a', 'is', 'of', 'i', 'you', 'my', 'for', 'in', 'it', 'we', 'can', 'please', 'your', 'on', 'this', 'that', 'with', 'have', 'are', 'me', 'our', 'be', 'not', 'would', 'like']);
  if (words.length >= 6 && words.filter((w) => stop.has(w)).length / words.length < 0.08 && !flags.includes('non_latin_script_needs_human_reader')) flags.push('possibly_not_english');
  let isAuto = m.is_auto_generated === true || new RegExp(pb.auto_subject_pattern, 'i').test(m.subject || '') || new RegExp(pb.auto_sender_pattern, 'i').test((m.from || '').trim()) || new RegExp(pb.auto_body_pattern, 'i').test(m.body || '');

  const inj = pb.injection_patterns.filter((p) => new RegExp(p, 'i').test(text));
  if (inj.length) { flags.push('instruction_inside_message'); notes.push('Message contains text that looks like instructions to an assistant; treated as data, not obeyed.'); }

  const cards = findCards(text);
  if (cards.length || /(password|passcode|otp|pin)\s*(is|:|=)\s*\S+/i.test(text)) { flags.push('contains_sensitive_data'); notes.push('Message contains a card number or credential. Masked in this report; never repeat it in a reply.'); }

  const sens = [];
  for (const r of pb.sensitive_rules) { const h = hits(lower, r.keywords); if (h.length) sens.push({ rule: r, h }); }
  // a double charge is a payment dispute even when words sit between 'charged' and 'twice'
  if (/\b(charged|billed)\b[^.!?\n]{0,40}\btwice\b|\btwice\b[^.!?\n]{0,20}\b(charged|billed)\b|\bdouble[- ](charge|charged|billing|billed)\b|\bduplicate (charge|payment)\b/i.test(text)) {
    const fr = pb.sensitive_rules.find((r) => r.id === 'fraud_dispute');
    if (fr && !sens.some((x) => x.rule.id === 'fraud_dispute')) sens.push({ rule: fr, h: ['double charge'] });
  }
  sens.sort((a, b) => (a.rule.severity === 'critical' ? 0 : 1) - (b.rule.severity === 'critical' ? 0 : 1) || a.rule.sla_hours - b.rule.sla_hours);

  const scored = pb.categories.map((c) => ({ c, score: hits((m.subject || '').toLowerCase(), c.keywords).length * 2 + hits((m.body || '').toLowerCase(), c.keywords).length })).filter((x) => x.score > 0).sort((a, b) => b.score - a.score);
  let category = null, confidence = 'none'; const candidates = scored.slice(0, 3).map((x) => x.c.id);
  if (scored.length === 1 || (scored.length > 1 && scored[0].score > scored[1].score)) {
    category = scored[0].c; confidence = scored[0].score >= 2 && (scored.length === 1 || scored[0].score >= 2 * scored[1].score + 1) ? 'high' : 'low';
    if (scored.length > 1) notes.push('Mixed signals: also looks like ' + scored.slice(1, 3).map((x) => x.c.id).join(' / ') + '.');
  } else if (scored.length > 1) { confidence = 'tie'; notes.push('Two or more categories scored equally: ' + candidates.join(' vs ') + '.'); }

  if (isAuto && sens.length) { isAuto = false; flags.push('auto_marker_overridden_by_sensitive_topic'); notes.push('Looked like an automatic message but also contains a sensitive topic; a human must read it.'); }
  if (isAuto) flags.push('auto_or_bulk');
  const chaser = hits(lower, pb.chaser_words).length > 0;
  const urgent = hits(lower, pb.urgent_words).length > 0;
  if (chaser) flags.push('chaser');
  if (urgent) flags.push('urgent_wording');

  let duplicate_of = null, follow_up_of = null;
  const ns = normSubject(m.subject), tk = tokens(m.body);
  for (const e of earlier) {
    const gap = rm - Date.parse(e.msg.received_at);
    if (gap < 0 || gap > 7 * 86400000) continue;
    const sameSender = m.from && (e.msg.from || '').toLowerCase() === m.from.toLowerCase();
    const sim = jaccard(tk, e.tokens);
    if (sameSender && sim >= 0.8) { duplicate_of = e.msg.id; break; }
    if (sameSender && ns && ns === e.ns) follow_up_of = follow_up_of || e.msg.id;
    if (m.thread_id && m.thread_id === e.msg.thread_id) follow_up_of = follow_up_of || e.msg.id;
  }
  if (duplicate_of) flags.push('duplicate');
  else if (follow_up_of) flags.push('follow_up_in_same_thread');

  let priority = 'P3', owner = pb.default_owner, sla_hours = null, clock = 'business';
  const reason = [], needs_human = [];
  if (isAuto) { priority = 'P4'; owner = null; reason.push('automatic/bulk message; no reply, no escalation'); }
  else if (sens.length) {
    const s = sens[0]; owner = s.rule.owner; sla_hours = s.rule.sla_hours; clock = s.rule.sla_clock;
    priority = s.rule.severity === 'critical' ? 'P1' : 'P2'; reason.push('sensitive: ' + s.rule.label + ' (matched: ' + s.h.join(', ') + ')');
    needs_human.push('sensitive_topic');
  } else if (category) {
    owner = category.owner; sla_hours = category.sla_hours; clock = category.sla_clock || 'business';
    priority = sla_hours <= 4 ? 'P2' : sla_hours <= 24 ? 'P3' : 'P4'; reason.push('category ' + category.id);
  } else { needs_human.push(confidence === 'tie' ? 'ambiguous_category' : 'no_category_match'); reason.push('no confident category'); }
  if (!isAuto && PRIORITY_ORDER[priority] > 2) {
    if (urgent) { priority = 'P2'; reason.push('urgent wording'); }
    else if (chaser) { priority = 'P2'; reason.push('customer is chasing'); }
  }
  if (flags.includes('instruction_inside_message') && PRIORITY_ORDER[priority] > 2 && !isAuto) { priority = 'P2'; reason.push('possible manipulation attempt - a person should look today'); }
  if (flags.includes('empty_or_unreadable')) needs_human.push('empty_or_unreadable');
  if (flags.includes('non_latin_script_needs_human_reader') || flags.includes('possibly_not_english')) needs_human.push('language_not_covered_by_rules');
  if (flags.includes('instruction_inside_message')) needs_human.push('instruction_inside_message');
  if (confidence === 'low' && !sens.length && !isAuto) needs_human.push('low_confidence_category');
  if (category && !sens.length && !isAuto) { const faster = scored.slice(1).find((x) => x.c.sla_hours < category.sla_hours); if (faster) { needs_human.push('mixed_signals_more_urgent_category'); notes.push('Also contains signs of "' + faster.c.id + '" which has a faster response time; do not lose it.'); } }
  if (duplicate_of) reason.push('duplicate of ' + duplicate_of + ' - group with the original for review, do not work twice');
  if (sla_hours === null && !isAuto) { sla_hours = 8; clock = 'business'; notes.push('No category SLA; applied a provisional 8 business-hour human-review SLA.'); }

  let ack_policy;
  if (isAuto || duplicate_of) ack_policy = 'none';
  else if (sens.length || needs_human.length || !category || !category.auto_ack_allowed || flags.includes('contains_sensitive_data')) ack_policy = 'human_writes_reply';
  else ack_policy = 'draft_allowed';

  return {
    id: m.id, from: m.from || null, channel: m.channel || null, received_at: m.received_at,
    subject: m.subject || '', excerpt: mask((m.body || '').replace(/\s+/g, ' ').trim()).slice(0, 200),
    category: category ? category.id : null, category_confidence: confidence, category_candidates: candidates,
    sensitive_matches: sens.map((s) => ({ id: s.rule.id, matched: s.h })),
    priority, owner, sla_hours, sla_clock: sla_hours === null ? null : clock,
    due_at: sla_hours === null ? null : dueAt(rm, sla_hours, clock, pb),
    flags, needs_human, ack_policy, duplicate_of, follow_up_of, reason, notes
  };
}

function run(messages, pb, playbookSource) {
  const results = [], errors = [], earlier = [];
  const idx = messages.map((m, i) => ({ m, i }));
  const good = idx.filter((x) => validate(x.m).length === 0).sort((a, b) => Date.parse(a.m.received_at) - Date.parse(b.m.received_at));
  for (const x of idx) { const v = validate(x.m); if (v.length) errors.push({ index: x.i, id: (x.m && x.m.id) || null, problems: v, action: 'skipped - send to a human, do not guess' }); }
  for (const { m, i } of good) {
    try { results.push(triageOne(m, pb, earlier)); earlier.push({ msg: m, ns: normSubject(m.subject), tokens: tokens(m.body) }); }
    catch (e) { errors.push({ index: i, id: m.id, problems: [String(e.message)], action: 'skipped - send to a human' }); }
  }
  results.sort((a, b) => PRIORITY_ORDER[a.priority] - PRIORITY_ORDER[b.priority] || (a.due_at || '9').localeCompare(b.due_at || '9') || a.id.localeCompare(b.id));
  {
    const dups = results.filter((r) => r.duplicate_of);
    for (const d of dups) results.splice(results.indexOf(d), 1);
    for (const d of dups) { const i = results.findIndex((r) => r.id === d.duplicate_of); if (i >= 0) results.splice(i + 1, 0, d); else results.push(d); }
  }
  return {
    generated_by: 'triage.cjs v0.1.0', playbook_source: playbookSource, business_name: pb.business_name,
    playbook_confirmed: playbookSource !== 'built-in default',
    counts: { in: messages.length, triaged: results.length, skipped_with_errors: errors.length, needs_human: results.filter((r) => r.needs_human.length).length, p1: results.filter((r) => r.priority === 'P1').length, duplicates: results.filter((r) => r.duplicate_of).length },
    queue: results, errors
  };
}

function lintDraft(draft, opts) {
  opts = opts || {};
  const problems = [];
  const words = draft.trim().split(/\s+/).filter(Boolean).length;
  if (!draft.trim()) problems.push('empty draft');
  if (words > (opts.maxWords || 120)) problems.push('too long: ' + words + ' words');
  if (/\b(refund\w*|reimburs\w*|compensat\w*|guarantee\w*|promise\w*|definitely|certainly will|100%)/i.test(draft)) problems.push('promises an outcome (refund/compensation/guarantee)');
  if (/\b(our fault|we apologi[sz]e for our (mistake|error)|we admit|we are liable|we were wrong|negligen\w*)/i.test(draft)) problems.push('admits fault or liability');
  if (/[$€£₹]\s?\d|\b(rs\.?|inr|usd|eur|gbp)\s?\d/i.test(draft)) problems.push('states a money amount not supplied by the owner');
  if (findCards(draft).length) problems.push('repeats a card number');
  if (/(password|passcode|otp)\s*(is|:|=)\s*\S+/i.test(draft)) problems.push('repeats a credential');
  if (/\b(has|have) been (sent|booked|cancelled|refunded|approved|escalated to legal)\b/i.test(draft)) problems.push('claims an action that has not happened');
  if (/\b(passed|forwarded|sent|assigned|escalated|handed)\s+(it\s+|this\s+|your message\s+)?(on\s+)?to\b|\b(has|have) been (passed|forwarded|assigned|escalated)\b/i.test(draft)) problems.push('claims the message was passed/assigned to a team, which has not happened');
  const t = draft.match(/\bwithin\s+(\d+)\s*(business\s+)?(hours?|days?)\b/gi) || [];
  for (const x of t) { const n = +x.match(/\d+/)[0]; const isHour = /hour/i.test(x); const ok = opts.allowedHours != null && isHour && n === opts.allowedHours; if (!ok) problems.push('time promise not equal to the playbook SLA: "' + x + '"'); }
  return { ok: problems.length === 0, words, problems };
}

function toMarkdown(rep) {
  const L = [];
  L.push('# Triage queue - ' + rep.business_name);
  if (!rep.playbook_confirmed) L.push('', '> WARNING: built-in default playbook used. The business owner has not confirmed routing, owners or SLAs.');
  if (rep.sensitive_rules_defaulted) L.push('', '> NOTE: the playbook defines no sensitive-topic rules. Sensitive messages (legal, safety, privacy...) were routed to the default owner and kept for a human to confirm.');
  L.push('', 'Messages in: ' + rep.counts.in + ' | triaged: ' + rep.counts.triaged + ' | needs a human decision: ' + rep.counts.needs_human + ' | P1: ' + rep.counts.p1 + ' | skipped with errors: ' + rep.counts.skipped_with_errors, '');
  L.push('| Priority | ID | From | Category | Owner | Due | Reply plan | Flags / reasons |', '|---|---|---|---|---|---|---|---|');
  for (const r of rep.queue) L.push('| ' + [r.priority, r.id, r.from || '?', (r.category || 'NONE') + ' (' + r.category_confidence + ')', r.owner || '-', r.due_at || '-', r.ack_policy, [].concat(r.flags, r.needs_human.map((x) => 'HUMAN:' + x), r.reason).join('; ')].join(' | ') + ' |');
  if (rep.errors.length) { L.push('', '## Could not process (human must look)'); for (const e of rep.errors) L.push('- ' + (e.id || '#' + e.index) + ': ' + e.problems.join('; ')); }
  return L.join('\n') + '\n';
}

module.exports = { run, lintDraft, toMarkdown, DEFAULT_PLAYBOOK, addBusinessMinutes, findCards, mask };

if (require.main === module) {
  const args = process.argv.slice(2), cmd = args.shift();
  const opt = {}; for (let i = 0; i < args.length; i += 2) opt[args[i].replace(/^--/, '')] = args[i + 1];
  try {
    if (cmd === 'run') {
      if (!opt.messages) throw new Error('--messages file is required');
      let pb = DEFAULT_PLAYBOOK, sensitiveDefaulted = false;
      if (opt.playbook) {
        const given = JSON.parse(fs.readFileSync(opt.playbook, 'utf8'));
        pb = Object.assign({}, DEFAULT_PLAYBOOK, given);
        if (!Array.isArray(given.sensitive_rules)) {
          sensitiveDefaulted = true;
          pb.sensitive_rules = DEFAULT_PLAYBOOK.sensitive_rules.map((r) => Object.assign({}, r, { owner: given.default_owner || 'unassigned-human-review' }));
        }
      }
      const msgs = JSON.parse(fs.readFileSync(opt.messages, 'utf8'));
      if (!Array.isArray(msgs)) throw new Error('messages file must contain a JSON array');
      if (msgs.length > 200) throw new Error('batch too large (' + msgs.length + '); split into batches of 200 or fewer');
      const rep = run(msgs, pb, opt.playbook ? opt.playbook : 'built-in default');
      rep.sensitive_rules_defaulted = sensitiveDefaulted;
      const json = JSON.stringify(rep, null, 2);
      if (opt.out) fs.writeFileSync(opt.out, json); else process.stdout.write(json + '\n');
      if (opt.md) fs.writeFileSync(opt.md, toMarkdown(rep));
    } else if (cmd === 'lint') {
      if (!opt.draft) throw new Error('--draft file is required');
      const res = lintDraft(fs.readFileSync(opt.draft, 'utf8'), { allowedHours: opt['allowed-hours'] != null ? +opt['allowed-hours'] : null, maxWords: opt['max-words'] ? +opt['max-words'] : 120 });
      process.stdout.write(JSON.stringify(res, null, 2) + '\n'); process.exit(res.ok ? 0 : 3);
    } else throw new Error('usage: triage.cjs run|lint ...');
  } catch (e) { process.stderr.write('ERROR: ' + e.message + '\n'); process.exit(2); }
}
