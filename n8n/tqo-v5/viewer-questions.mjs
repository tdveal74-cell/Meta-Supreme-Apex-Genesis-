import {readFileSync} from 'node:fs';

export const questions = readFileSync(
  new URL('../../services/agents/viewer_questions.txt', import.meta.url), 'utf8'
).trim();

// Both reviewed predecessors are exact prefixes. Test longest first.
const prior = questions.slice(0, questions.indexOf(' Where editable,'));
const original = prior.slice(0, prior.indexOf(' For open audience work,'));
if (!original || !prior.startsWith(original) || original === prior || !prior.endsWith('thumbnail passed.'))
  throw Error('Check viewer rule boundaries');
export function upgradeQuestions(text) {
  if (!text.includes(original)) return text;
  if (text.split(original).length !== 2) throw Error('Duplicate viewer review');
  if (text.includes(questions)) return text;
  return text.replace(text.includes(prior) ? prior : original, () => questions);
}
