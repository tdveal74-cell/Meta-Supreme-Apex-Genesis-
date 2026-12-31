import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';

import {integrateStory} from './story.mjs';

for (const stage of ['script', 'qc']) {
  const base = readFileSync(new URL('./build_' + stage + '_prompt.js', import.meta.url), 'utf8');
  for (const show of ['TQO', 'NCO']) test(show + ' ' + stage + ' storytelling', () => {
    const src = integrateStory(base,stage);
    assert.equal(integrateStory(src,stage),src);
    assert.throws(() => integrateStory(base+' ',stage));
    assert.throws(() => integrateStory(src+src,stage));
    const legacy = src.split('\n').filter(l => !l.includes('Within the same AA1 decision')).join('\n');
    assert.equal(integrateStory(legacy,stage),src);
    assert.throws(() => integrateStory(src.replace('Send:', 'Push:'),stage));
    const prior = legacy.split('\n').filter(l => !l.includes('Audio-first performance inside AA1')).join('\n');
    assert.equal(integrateStory(prior,stage),src);
    assert.throws(() => integrateStory(src.replace('01 Audio first','bad'),stage));
    const row = {Topic:'fixture', channel:show, show, tagline:'fixed', tagline2:'fixed', id:'sample'};
    const run = () => Function('$','$json',src)(() => ({first:()=>({json:row})}), row)[0].json;
    const out = run();
    assert.deepEqual(run(),out);
    const body = out.body ?? out.claudeBody;
    assert.equal(body.system.split('Audio-first performance inside AA1').length,2);
    assert.equal(body.system.match(/^\d{2} [A-Z]/gm).filter(x => Number(x.slice(0,2)) <= 12).length,12);
    assert.equal(body.system.split('Storytelling inside AA1:').length,2);
    for (const step of ['Believe','Care','Want','Build','Withhold','Rewrite','Stop','Stay','Feel','Finish','Send'])
      assert.ok(body.system.includes(step + ':'));
    assert.equal(body.system.includes('documented receipt'),show === 'NCO');
    assert.equal(body.system.includes('visible next action'),show === 'TQO');
    for (const cue of ['first editable beat', 'time or passage', 'new evidence or stakes', 'second look'])
      assert.equal(body.system.split(cue).length, 2);
    assert.equal(body.messages.length,1);
    assert.equal(body.messages[0].role,'user');
    assert.ok(!body.messages[0].content.includes('Storytelling inside AA1:'));
  });
}

import {integrateRetention} from './retention.mjs';
test('route only the reviewed show and node, reusing the existing transform', () => {
  const workflow = 'qEkGOUsNyVaRAmm6';
  for (const stage of ['script','qc']) {
    const source = readFileSync(new URL('./build_' + stage + '_prompt.js', import.meta.url), 'utf8');
    const name = stage === 'qc' ? 'Build QC Prompt' : 'Build Script Prompt';
    const result = integrateRetention(workflow,name,source);
    assert.equal(result,integrateStory(source,stage));
    assert.equal(integrateRetention(workflow,name,result),result);
    assert.throws(() => integrateRetention('unknown',name,source));
    assert.throws(() => integrateRetention(workflow,'Series Addendum',source));
    for (const other of ['Build Packaging Prompt','Build Doctor Prompt','Build Brief Prompt','Package: Build Prompt'])
      assert.throws(() => integrateRetention(workflow,other,source));
  }
});

import {questions} from './viewer-questions.mjs';
import {sourceFor} from './published-story.mjs';

test('the single viewer review keeps each question and the release boundary', () => {
  for (const stage of ['Stop','Stay','Feel','Finish','Send'])
    assert.equal(questions.split(stage + ':').length,2);
  assert.ok(questions.includes('No extra CTA'));
  for (const stage of ['script','qc']) {
    const base = readFileSync(new URL('./build_' + stage + '_prompt.js', import.meta.url),'utf8');
    const src = integrateStory(base,stage);
    assert.equal(src.split(questions).length,2);
    assert.throws(() => integrateStory(src.replace(questions,questions + questions),stage));
  }
});

test('reviewed live nodes refuse mismatched workflows and edited inputs', () => {
  const routes = [
    ['qEkGOUsNyVaRAmm6',['Build Script Prompt','Build QC Prompt','Build Brief Prompt',
      'Build Doctor Prompt','Build Packaging Prompt','Package: Build Prompt']],
    ['WYFKWPWUHZUWL6Q3',['Packaging agent (Claude)']],
    ['FdQgiX2Thgk38CSa',['Validate and Plan']]
  ];
  const seen = new Set();
  for (const [id,names] of routes) for (const name of names) {
    const {published} = sourceFor(id,name);
    assert.match(published,/^[0-9a-f]{64}$/);
    seen.add(published);
    assert.throws(() => integrateRetention(id,name,'unreviewed draft'));
    assert.throws(() => integrateRetention('unknown',name,'unreviewed draft'));
  }
  assert.equal(seen.size,8);
});

test('previous viewer rules upgrade once and reject drift', () => {
  const prior = questions.split(' For open audience work,')[0];
  assert.ok(prior.length < questions.length);
  for (const stage of ['script','qc']) {
    const base = readFileSync(new URL('./build_' + stage + '_prompt.js', import.meta.url),'utf8');
    const now = integrateStory(base, stage);
    const old = now.replace(questions, prior);
    assert.equal(integrateStory(old, stage), now);
    assert.throws(() => integrateStory(old.replace(prior, prior + prior), stage));
    assert.throws(() => integrateStory(old.replace('Stay:', 'Drift:'), stage));
  }
});

test('upgrade the audience edition once, preserve surrounding gates and reject drift', () => {
  const previous = questions.split(' Where editable,')[0];
  for (const stage of ['script','qc']) {
    const base = readFileSync(new URL('./build_' + stage + '_prompt.js', import.meta.url),'utf8');
    const now = integrateStory(base, stage);
    assert.ok(now.includes('material, action and space'));
    const old = now.replace(questions,previous);
    assert.equal(integrateStory(old,stage),now);
    assert.equal(integrateStory(now,stage),now);
    assert.throws(() => integrateStory(old.replace('thumbnail passed.', 'thumbnail changed.'),stage));
    assert.throws(() => integrateStory(now + previous,stage));
  }
});

test('TL100 upgrades the sound edition once for script and QC', () => {
  const sound=questions.split(' TubeLab TL100.')[0];
  for (const stage of ['script','qc']) {
    const base=readFileSync(new URL('./build_'+stage+'_prompt.js',import.meta.url),'utf8');
    const current=integrateStory(base,stage);
    const old=current.replace(questions,()=>sound);
    assert.equal(integrateStory(old,stage),current);
    assert.equal(integrateStory(current,stage),current);
    assert.throws(()=>integrateStory(current.replace('TL89 ','TL88 '),stage));
    for (const show of ['TQO','NCO']) {
      const row={Topic:'fixture',channel:show,show,id:'sample',tagline:'fixed',tagline2:'fixed'};
      const out=Function('$','$json',current)(()=>({first:()=>({json:row})}),row)[0].json;
      const system=(out.body??out.claudeBody).system;
      assert.equal(system.split(questions).length,2);
      assert.equal(system.split('make calls. ').at(-1).match(/\bTL\d+ /g).length,100);
    }
  }
});

test('viewer text round trips in both published JavaScript literal styles', () => {
  for (const quote of ["'", '"']) {
    assert.equal(Function('return ' + quote + questions + quote)(), questions);
  }
});

test('Sentient 05 through 20 extend the title edition exactly once', () => {
  const [titles, options, duplicate] = questions.split(' Sentient story options');
  assert.equal(duplicate, undefined);
  assert.deepEqual(options.match(/\b\d{2} /g),Array.from({length:16},(_,k)=>String(k+5).padStart(2,'0')+' '));
  assert.ok(options.includes('Never obscure facts'));
  assert.equal(titles.match(/\bTL\d+ /g).length,100);
  for (const stage of ['script','qc']) {
    const base = readFileSync(new URL('./build_'+stage+'_prompt.js',import.meta.url),'utf8');
    const now = integrateStory(base,stage);
    const before = now.replace(questions,()=>titles);
    assert.equal(integrateStory(before,stage),now);
    assert.equal(integrateStory(now,stage),now);
    assert.throws(()=>integrateStory(before + titles,stage));
    assert.throws(()=>integrateStory(now.replace('13 Resolve','13 Drop'),stage));
  }
});

test('edit review preserves the previous Sentient edition and rejects drift', () => {
  const titles = questions.split(' Edit review.')[0];
  for (const stage of ['script','qc']) {
    const base = readFileSync(new URL('./build_'+stage+'_prompt.js',import.meta.url),'utf8');
    const current = integrateStory(base,stage);
    const previous = current.replace(questions,()=>titles);
    assert.equal(integrateStory(previous,stage),current);
    assert.equal(current.split(' Edit review.').length,2);
    assert.throws(()=>integrateStory(current.replace('all gates. Missing','no gates. Missing'),stage));
    assert.throws(()=>integrateStory(current+titles,stage));
  }
});

test('directing notes upgrade once and retain source protections', () => {
  const edit = questions.split(' Directing notes.')[0];
  assert.deepEqual(questions.match(/\bD\d\d\b/g),
    Array.from({length:10},(_,i)=>'D'+String(i+1).padStart(2,'0')));
  for (const stage of ['script','qc']) {
    const base = readFileSync(new URL('./build_'+stage+'_prompt.js',import.meta.url),'utf8');
    const now = integrateStory(base,stage);
    const before = now.replace(questions,()=>edit);
    assert.equal(integrateStory(before,stage),now);
    assert.equal(integrateStory(now,stage),now);
    assert.throws(()=>integrateStory(now.replace('D07 Name','D07 Ignore'),stage));
    assert.throws(()=>integrateStory(now + edit,stage));
  }
});

test('selective review is advisory and preserves every earlier check', async () => {
  const {createHash} = await import('node:crypto');
  const marker = ' Selective test rendering.';
  const [prior, rule, extra] = questions.split(' Evidence review.')[0].split(marker);
  assert.equal(extra, undefined);
  assert.ok(prior.includes(' Directing notes.'));
  assert.equal(createHash('sha256').update(marker + rule).digest('hex'),
    'd652f6b8adade3d0b0a7c5965fddc7618f5482c37282a5790bd99db55b4e3f95');
  assert.ok(rule.includes('Never skip mandatory QC.'));
  assert.ok(rule.endsWith('No render, retry, spend, upload, approval or release is authorized.'));
  for (const stage of ['script','qc']) {
    const base = readFileSync(new URL('./build_'+stage+'_prompt.js',import.meta.url),'utf8');
    const now = integrateStory(base,stage);
    assert.equal(now.split(marker).length,2);
    assert.equal(integrateStory(now.replace(questions,()=>prior),stage),now);
    assert.equal(integrateStory(now,stage),now);
    assert.throws(()=>integrateStory(now.replace('Never skip mandatory QC.', 'Skip QC.'),stage));
    assert.throws(()=>integrateStory(now+prior,stage));
  }
});

test('evidence review upgrades selective guidance once and preserves prior gates', () => {
  const selective = questions.split(' Evidence review.')[0];
  for (const stage of ['script','qc']) {
    const base = readFileSync(new URL('./build_'+stage+'_prompt.js',import.meta.url),'utf8');
    const src = integrateStory(base,stage);
    assert.equal(integrateStory(src.replace(questions,()=>selective),stage),src);
    assert.equal(src.split(' Evidence review.').length,2);
    assert.equal(integrateStory(src,stage),src);
    assert.throws(()=>integrateStory(src.replace('Hold conflicts.', 'Ignore conflicts.'),stage));
    assert.throws(()=>integrateStory(src+selective,stage));
  }
});
