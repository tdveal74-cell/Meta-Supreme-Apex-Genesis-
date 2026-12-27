// n8n Credit Floor body. Passing is a balance observation only.
const FLOOR = 100;
const r = $input.first()?.json;
const invalid = () => { throw new Error('Refusing to research: could not read the Firecrawl balance.'); };
const own = (o,k) => Object.prototype.hasOwnProperty.call(o,k);
const valid = o => o && typeof o === 'object' && !Array.isArray(o)
  && (!own(o,'success') || o.success === true) && !own(o,'error')
  && !own(o,'credits') && !own(o,'errors')
  && ['status','statusCode'].every(k => !own(o,k) || o[k] === 200);
if (!valid(r)) invalid();
const d = own(r,'data') ? r.data : r;
if (!valid(d)) invalid();
const values = o => ['remainingCredits','remaining_credits'].filter(k=>own(o,k)).map(k=>o[k]);
const raw = values(d);
if (!raw.length) invalid();
if (d !== r) raw.push(...values(r));
const nums = raw.map(x => {
  if (typeof x === 'string' && /^(0|[1-9][0-9]*)$/.test(x)) x = Number(x);
  if (!Number.isSafeInteger(x) || x < 0) invalid();
  return x;
});
const remaining = nums[0];
if (nums.some(x => x !== remaining)) invalid();
if (remaining < FLOOR) throw new Error('Refusing to research: Firecrawl has ' + remaining + ' credits left, under the floor of ' + FLOOR + '.');
return [{ json: { firecrawlCredits: remaining } }];
