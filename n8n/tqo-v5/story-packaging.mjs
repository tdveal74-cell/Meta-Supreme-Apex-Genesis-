// Pure transformation for QO 01's Packaging agent JSON body. No API calls.
import {questions, upgradeQuestions} from './viewer-questions.mjs';
import {createHash} from 'node:crypto';
const sha = s => createHash('sha256').update(s).digest('hex');
const sourceHash = 'f2847cbe9aea45141e3097eef4d49bafa3660236eb2517016b8d5d4c9229e8cd';
const anchor = 'You write YouTube packaging, not scripts. ';
const rule = 'Storytelling inside AA1: reuse the source decision once. Believe: ground the angle in the supplied script. Care: identify who bears the cost. Want: promise one concrete outcome. Build: connect that promise to demonstrated proof. Withhold: leave discovery for the video without concealing material limits. Plan title and thumbnail before production when possible. Match the first editable beat and locate the answer in the source. Reuse a real clue for a second look. Rewrite: remove any unsupported claim. Preserve the existing output contract. ';
export function integratePackaging(body) {
  body = upgradeQuestions(body);
  const updated = rule + questions + ' ';
  for (const version of [updated, rule]) {
    if (body.includes(anchor + version)) {
      body = body.replace(anchor + version, anchor);
      break;
    }
  }
  if (sha(body) !== sourceHash || body.split(anchor).length !== 2)
    throw Error('Packaging source changed. Review the published version.');
  return body.replace(anchor, () => anchor + updated);
}
