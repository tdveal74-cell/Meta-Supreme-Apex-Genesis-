// Pure transform of reviewed, published prompt fields only. Never pass a workflow draft.
import {createHash} from 'node:crypto';
import {integrateStory} from './story.mjs';

const digest = value => createHash('sha256').update(value).digest('hex');
const sources = [
  ["FdQgiX2Thgk38CSa","Validate and Plan","81d1b5ee9238e44b6de4394f29a6b6c06dfb4fb7a7f45a248fcccf1a6a0cc8de"],
  ["WYFKWPWUHZUWL6Q3","Packaging agent (Claude)"],
  ["qEkGOUsNyVaRAmm6","Build Brief Prompt","c456ed46c1f643a98b1ff238864a8b43f252225449bdf5f54e59364e735c359b"],
  ["qEkGOUsNyVaRAmm6","Build Doctor Prompt","e467b74a0bdae000f860e2db8e1b5da2c271f51da6500e57ca4a8c93207cc9fb"],
  ["qEkGOUsNyVaRAmm6","Build Packaging Prompt","91a741b02000c87c34a4f3cb84c1e577e7afc41bc726302aaa02acbd51144b92"],
  ["qEkGOUsNyVaRAmm6","Build QC Prompt"],
  ["qEkGOUsNyVaRAmm6","Build Script Prompt"],
  ["qEkGOUsNyVaRAmm6","Package: Build Prompt","068c6b7f57b81f029c7a8ce64769249b2af30fa818c5d9d11f2257c7dbe369d3"],
];
const main = new Map([['Build Script Prompt','script'], ['Build QC Prompt','qc'],
  ['Packaging agent (Claude)','packaging']]);

export function integrateRetention(id, name, value) {
  const source = sources.find(([workflow,node]) => workflow === id && node === name);
  if (!source) throw Error('Unreviewed workflow or prompt');
  if (main.has(name)) return integrateStory(value,main.get(name));
  const anchor = name === 'Build Packaging Prompt' ? 'const system = brand.concat([' : 'const system = [';
  const rule = 'Reuse the AA1 review once for open creative decisions only. Skip fixed copy, factual extraction and locked work. TSWS stays Director-owned. Plan an honest title and thumbnail before production where applicable. Match the first editable beat to the promise. Pair each question with answer evidence at a time or passage. Change visuals only with new evidence or stakes. Keep a clue for a second look. Preserve deliberate ambiguity, disclosures, approved timing and the output schema. Mark missing proof unverified without inventing details.';
  const insert = anchor + '\n  ' + JSON.stringify(rule) + ',';
  const clean = value.replace(insert, anchor);
  if (digest(clean) !== source[2] || clean.split(anchor).length !== 2)
    throw Error('Published source changed. Recheck intent and draft separately.');
  return clean.replace(anchor, () => insert);
}
