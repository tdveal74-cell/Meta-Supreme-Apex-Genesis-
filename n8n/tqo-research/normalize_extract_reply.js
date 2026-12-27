// Claude answers {content:[{type:'text',text}]}. Quote Check reads choices[0].message.content, so hand it that shape.
// valid says whether the text parses as JSON; the next node retries once when it does not.
const r = $input.first().json || {};
const text = Array.isArray(r.content) ? r.content.filter(c => c.type === 'text').map(c => c.text).join('') : '';
const clean = text.trim().replace(/^```(?:json)?\s*/i, '').replace(/\s*```$/, '');
const s = clean.indexOf('{'), e = clean.lastIndexOf('}');
const json = (s >= 0 && e > s) ? clean.slice(s, e + 1) : clean;
let valid = false;
try { JSON.parse(json); valid = true; } catch (err) { valid = false; }
return [{ json: { choices: [{ message: { content: json } }], stop_reason: r.stop_reason || null, valid } }];
