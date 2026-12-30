import {readFileSync} from 'node:fs';

export const questions = readFileSync(
  new URL('../../services/agents/viewer_questions.txt', import.meta.url), 'utf8'
).trim();

const prior = "Within the same AA1 decision for open stories only, ask privately. Stop: what familiar scene contains one unexpected, supported detail? Stay: what question does it raise, and is the opening clear with sound off? Feel: whose choice makes the stakes visible? Finish: where does the story answer its promise through a consequence? Send: who would value a one-sentence retelling, and would it keep the necessary context? Preserve protected pauses, ambiguity, disclosures and locked work. No extra CTA, score, field or review.";
// Normalize only the reviewed predecessor. Callers still validate the stripped source digest.
export function upgradeQuestions(text) {
  if (text.includes(questions) || !text.includes(prior)) return text;
  if (text.split(prior).length !== 2) throw Error('Duplicate viewer review');
  return text.replace(prior, () => questions);
}
