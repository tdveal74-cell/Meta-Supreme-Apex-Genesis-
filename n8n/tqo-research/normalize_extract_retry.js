// Second try. Same reshape; if this reply is still not JSON, Quote Check writes its usual not-JSON note.
const r = $input.first().json || {};
const text = Array.isArray(r.content) ? r.content.filter(c => c.type === 'text').map(c => c.text).join('') : '';
const clean = text.trim().replace(/^```(?:json)?\s*/i, '').replace(/\s*```$/, '');
const s = clean.indexOf('{'), e = clean.lastIndexOf('}');
const json = (s >= 0 && e > s) ? clean.slice(s, e + 1) : clean;
return [{ json: { choices: [{ message: { content: json } }], stop_reason: r.stop_reason || null } }];
