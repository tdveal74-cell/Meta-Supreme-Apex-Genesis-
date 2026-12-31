import {readFileSync} from 'node:fs';

export const questions = readFileSync(
  new URL('../../services/agents/viewer_questions.txt', import.meta.url), 'utf8'
).trim();

// Accept exact predecessors longest first, including the title edition.
const selective = questions.slice(0, questions.indexOf(' Evidence review.'));
if (!selective.endsWith('No render, retry, spend, upload, approval or release is authorized.')) throw Error('Check evidence boundary');
const directing = questions.slice(0, questions.indexOf(' Selective test rendering.'));
if (!directing.endsWith('No extra calls, output fields, trials, renders or release.')) throw Error('Check selective review boundary');
const edit = questions.slice(0, questions.indexOf(' Directing notes.'));
if (!edit.endsWith('No new fields, calls, renders or releases.')) throw Error('Check directing boundary');
const sentient = questions.slice(0, questions.indexOf(' Edit review.'));
if (!sentient.endsWith('No extra fields, calls or release authority.')) throw Error('Check edit boundary');
const titles = questions.slice(0, questions.indexOf(' Sentient story options'));
if (!titles.endsWith('TL100 Explain a personal survival scenario.')) throw Error('Check story boundary');
const sound = questions.slice(0, questions.indexOf(' TubeLab TL100.'));
if (!sound.endsWith('authorized by this guidance.')) throw Error('Check title boundary');
const prior = questions.slice(0, questions.indexOf(' Where editable,'));
const original = prior.slice(0, prior.indexOf(' For open audience work,'));
if (!original || !prior.startsWith(original) || original === prior || !prior.endsWith('thumbnail passed.'))
  throw Error('Check viewer rule boundaries');
export function upgradeQuestions(text) {
  if (!text.includes(original)) return text;
  if (text.split(original).length !== 2) throw Error('Duplicate viewer review');
  if (text.includes(questions)) return text;
  const previous = text.includes(selective) ? selective : text.includes(directing) ? directing : text.includes(edit) ? edit : text.includes(sentient) ? sentient : text.includes(titles) ? titles : text.includes(sound) ? sound : text.includes(prior) ? prior : original;
  return text.replace(previous, () => questions);
}
