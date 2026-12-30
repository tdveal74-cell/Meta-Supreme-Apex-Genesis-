// Published prompts carry additional approved instructions. Keep those bytes intact.
// Input is one prompt field. This function has no workflow write or publish capability.
import {createHash} from 'node:crypto';
import {questions, upgradeQuestions} from './viewer-questions.mjs';

// Each row holds workflow, node, reviewed published digest and legacy base digest.
// Legacy script, QC and QO packaging digests are checked in their existing adapters.
const reviewed = [
  ["qEkGOUsNyVaRAmm6", "Build Brief Prompt", "2fbf043808c7f7a1bbe0e48bee18d5ce4e974260f9ca4fc7a3165ed622b56c89", "c456ed46c1f643a98b1ff238864a8b43f252225449bdf5f54e59364e735c359b"],
  ["qEkGOUsNyVaRAmm6", "Build Doctor Prompt", "cc716bde1c73a3a67e883dae35738021d15d07e4085cbb73f697dc2b2e885a09", "e467b74a0bdae000f860e2db8e1b5da2c271f51da6500e57ca4a8c93207cc9fb"],
  ["qEkGOUsNyVaRAmm6", "Build Packaging Prompt", "d059a6372337a28abe4e9a6bc866e26224d9d0b58242c99055d646d9879c2003", "91a741b02000c87c34a4f3cb84c1e577e7afc41bc726302aaa02acbd51144b92"],
  ["qEkGOUsNyVaRAmm6", "Build QC Prompt", "94b562384c4553bc8f6e64a8f3661e012f966b615cdbfcc59748709542ce217f", null],
  ["qEkGOUsNyVaRAmm6", "Build Script Prompt", "dc6bcc3c8b035f2f1da02259c98e0cf7535f7bffaa04704ed7bb9e7ec9eb797e", null],
  ["qEkGOUsNyVaRAmm6", "Package: Build Prompt", "b93d7e5702f345e8c326a9fa9126cfd764384df8ef7876e9b87a1163d1d79341", "068c6b7f57b81f029c7a8ce64769249b2af30fa818c5d9d11f2257c7dbe369d3"],
  ["WYFKWPWUHZUWL6Q3", "Packaging agent (Claude)", "b909683b130d63acb8c6a7780ae72b39c62cc7664434f082e9b25315456cbf85", null],
  ["FdQgiX2Thgk38CSa", "Validate and Plan", "099ba76644d0083e3c0f00bfe17984025940dd1586d81106dee33f226c07ed81", "81d1b5ee9238e44b6de4394f29a6b6c06dfb4fb7a7f45a248fcccf1a6a0cc8de"],
];

export function sourceFor(id, name) {
  const match = reviewed.find(([workflow,node]) => workflow === id && node === name);
  return match && {published: match[2], base: match[3]};
}

export function reviewPublished(id, name, value) {
  value = upgradeQuestions(value);
  const source = sourceFor(id, name);
  if (!source) throw Error('Unreviewed workflow or prompt');
  const anchor = name === 'Packaging agent (Claude)' ? 'Preserve the existing output contract.'
    : ['Build Script Prompt','Build QC Prompt'].includes(name)
      ? 'Preserve fixed wording, accuracy and all existing gates.'
      : 'Mark missing proof unverified without inventing details.';
  const updated = anchor + ' ' + questions;
  const clean = value.replace(updated, () => anchor);
  if (createHash('sha256').update(clean).digest('hex') !== source.published) return null;
  if (clean.split(anchor).length !== 2 || clean.includes(questions))
    throw Error('Ambiguous viewer review');
  return clean.replace(anchor, () => updated);
}
