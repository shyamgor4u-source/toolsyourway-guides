const fs=require('node:fs');
if(!process.argv[2]){console.error('Usage: node prioritize.js INPUT.json');process.exit(2);}
const data=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const $input={first:()=>({json:data})};
const result=(function(){
// Self-contained n8n Code-node body. All dates are explicit calendar dates.
const input = $input.first().json;
const dateMs = value => {
  if (typeof value !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(value)) return NaN;
  const ms = Date.parse(value + 'T00:00:00Z');
  return Number.isFinite(ms) && new Date(ms).toISOString().slice(0, 10) === value ? ms : NaN;
};
if (!input || !Array.isArray(input.tasks)) throw new Error('Tasks must be a list.');
if (!Number.isFinite(dateMs(input.today))) throw new Error('Set today to a real date in YYYY-MM-DD format.');
if (!Number.isInteger(input.limit) || input.limit < 1 || input.limit > 10) throw new Error('Choose a limit from 1 to 10.');
const idCounts = new Map();
for (const task of input.tasks) {
  if (task && typeof task.id === 'string' && task.id.trim()) {
    const id = task.id.trim();
    idCounts.set(id, (idCounts.get(id) || 0) + 1);
  }
}
const invalid = [], completed = [], blocked = [], eligible = [];
input.tasks.forEach((task, index) => {
  const row = index + 1;
  if (!task || typeof task !== 'object' || Array.isArray(task)) {
    invalid.push({row, errors:['Task must be an object.']}); return;
  }
  const id = typeof task.id === 'string' ? task.id.trim() : '';
  const title = typeof task.title === 'string' ? task.title.trim() : '';
  const status = typeof task.status === 'string' ? task.status.trim().toLowerCase() : '';
  const due = task.due === undefined || task.due === null ? '' : task.due;
  const errors = [];
  if (!id) errors.push('Missing task ID.');
  if (idCounts.get(id) > 1) errors.push('Duplicate task ID; resolve both records.');
  if (!title) errors.push('Missing task title.');
  if (!Number.isInteger(task.importance) || task.importance < 1 || task.importance > 5) errors.push('Importance must be an integer from 1 to 5.');
  if (!['open','done','blocked'].includes(status)) errors.push('Status must be open, done or blocked.');
  if (due !== '' && !Number.isFinite(dateMs(due))) errors.push('Due date must be blank or a real YYYY-MM-DD date.');
  if (errors.length) { invalid.push({row,id,title,errors}); return; }
  const cleaned = {id,title,due,importance:task.importance,status};
  if (status === 'done') {completed.push(cleaned);return;}
  if (status === 'blocked') {blocked.push(cleaned);return;}
  const bucket = due === '' ? 3 : due < input.today ? 0 : due === input.today ? 1 : 2;
  const reason = bucket === 0 ? 'Overdue' : bucket === 1 ? 'Due today' : bucket === 2 ? 'Upcoming deadline' : 'No deadline';
  eligible.push({...cleaned,bucket,reason});
});
eligible.sort((a,b) => a.bucket-b.bucket || b.importance-a.importance || a.due.localeCompare(b.due) || (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
const selected = eligible.slice(0,input.limit).map(({bucket,...task},i)=>({...task,rank:i+1,explanation:task.reason+'; importance '+task.importance+'/5'+(task.due?'; due '+task.due:'.')}));
const remaining = eligible.slice(input.limit).map(({bucket,...task})=>task);
return [{json:{
  workflow_id:'TYW-001',
  today:input.today,
  rules:'Overdue first, then due today, then upcoming, then undated. Within a group: higher importance, earlier due date, then task ID. Done and blocked tasks are not selected. Duplicate IDs are excluded.',
  selected,
  remaining,
  blocked,
  invalid,
  counts:{input:input.tasks.length,selected:selected.length,remaining:remaining.length,blocked:blocked.length,done:completed.length,invalid:invalid.length},
  needs_review:invalid.length>0||blocked.length>0,
  live_actions_performed:false,
  note:'Explicit-rule prioritization; no AI API called. Results are suggestions, not calendar bookings.'
}}];

})();
process.stdout.write(JSON.stringify(result[0].json,null,2));
