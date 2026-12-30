// Pure transform of reviewed, published prompt fields only. Never pass a workflow draft.
import {questions, upgradeQuestions} from './viewer-questions.mjs';
import {reviewPublished, sourceFor} from './published-story.mjs';
import {createHash} from 'node:crypto';
import {integrateStory} from './story.mjs';

const digest = value => createHash('sha256').update(value).digest('hex');
const main = new Map([['Build Script Prompt','script'], ['Build QC Prompt','qc'],
  ['Packaging agent (Claude)','packaging']]);

export function integrateRetention(id, name, value) {
  value = upgradeQuestions(value);
  const source = sourceFor(id, name);
  if (!source) throw Error('Unreviewed workflow or prompt');
  const published = reviewPublished(id, name, value);
  if (published !== null) return published;
  if (main.has(name)) return integrateStory(value,main.get(name));
  const anchor = name === 'Build Packaging Prompt' ? 'const system = brand.concat([' : 'const system = [';
  const rule = 'Reuse the AA1 review once for open creative decisions only. Skip fixed copy, factual extraction and locked work. TSWS stays Director-owned. Plan an honest title and thumbnail before production where applicable. Match the first editable beat to the promise. Pair each question with answer evidence at a time or passage. Change visuals only with new evidence or stakes. Keep a clue for a second look. Preserve deliberate ambiguity, disclosures, approved timing and the output schema. Mark missing proof unverified without inventing details.';
  const insert = text => anchor + '\n  ' + JSON.stringify(text) + ',';
  const updated = insert(rule + ' ' + questions);
  const clean = value.replace(value.includes(updated) ? updated : insert(rule), anchor);
  if (digest(clean) !== source.base || clean.split(anchor).length !== 2)
    throw Error('Published source changed. Recheck intent and draft separately.');
  return clean.replace(anchor, () => updated);
}
