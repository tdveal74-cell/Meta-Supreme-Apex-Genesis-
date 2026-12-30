// Transform one reviewed Code body locally. Never import a snapshot as a live workflow.
import {questions, upgradeQuestions} from './viewer-questions.mjs';
import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
import {integratePackaging} from './story-packaging.mjs';

const sha = s => createHash('sha256').update(s).digest('hex');
const performance = readFileSync(new URL('../../services/agents/performance.txt', import.meta.url), 'utf8').trim();
const line = '  ' + JSON.stringify(performance) + ',\n';
const stages = new Map([
  ['script', {
    accepted: ["8ef9ce1e82f48fe133be7d64bdde7a5949762fbce4a0bdfb1525a5fffcb7b7e4"],
    anchor: "  'EVIDENCE: NOTHING INVEN",
    insert: "  'Storytelling inside AA1: use once for open narrative choices only. Believe: ground the angle in sourced detail or labeled fiction. Care: show who bears the cost. Want: pose one answerable decision. Build: connect cause, choice and payoff. Withhold: show clues before interpretation, keeping evidence and disclosures visible. Match the first editable beat to the planned title and thumbnail. Pair each question with answer evidence and a time or passage. Change visuals only with new evidence or stakes. Keep one useful clue for a second look. Rewrite: tighten the weakest beat. Preserve fixed wording, accuracy and all existing gates.',\n  ctx.show === 'NCO' ? 'NCO Forge: keep training examples fictional and distinguish documented receipt from inferred arrival. Preserve instructor review.' : 'TQO: show a practical tradeoff and a visible next action. Never invent personal experience.',\n"
  }],
  ['qc', {
    accepted: ["e1861c1bf0b29acee228fa8fb7599b052fd61309a0b5e1c7b87a565f6f6284cc", "6e06aa03cadf0e1997f80e63924c38bc04981c08206c297743beb8bfa0d98411"],
    anchor: "  'You produce TWO verdict",
    insert: "  'Storytelling inside AA1: use once for open narrative choices only. Believe: ground the angle in sourced detail or labeled fiction. Care: show who bears the cost. Want: pose one answerable decision. Build: connect cause, choice and payoff. Withhold: show clues before interpretation, keeping evidence and disclosures visible. Match the first editable beat to the planned title and thumbnail. Pair each question with answer evidence and a time or passage. Change visuals only with new evidence or stakes. Keep one useful clue for a second look. Rewrite: tighten the weakest beat. Preserve fixed wording, accuracy and all existing gates.',\n  isNCO ? 'NCO Forge: keep training examples fictional and distinguish documented receipt from inferred arrival. Preserve instructor review.' : 'TQO: show a practical tradeoff and a visible next action. Never invent personal experience.',\n  'Check the same promise across the episode and batch. Cite a specific passage and correction in existing findings. Do not change scoring, blockers or output fields.',\n"
  }],
]);

export function integrateStory(body, stage) {
  body = upgradeQuestions(body);
  if (stage === 'packaging') return integratePackaging(body);
  const config = stages.get(stage);
  if (!config) throw Error('Unknown story stage');
  const {anchor, insert, accepted} = config;
  const previous = insert + line;
  const updated = previous + '  ' + JSON.stringify(questions) + ',\n';
  // Accept only a pristine reviewed body or an exact earlier insertion.
  for (const version of [updated, previous, insert, '']) {
    const clean = body.replace(version + anchor, () => anchor);
    if (accepted.includes(sha(clean)) && clean.split(anchor).length === 2)
      return clean.replace(anchor, () => updated + anchor);
  }
  throw Error('Story source changed. Check the current published node and draft.');
}

if (process.argv[1] && pathToFileURL(process.argv[1]).href === import.meta.url)
  process.stdout.write(integrateStory(readFileSync(0, 'utf8'), process.argv[2]));
