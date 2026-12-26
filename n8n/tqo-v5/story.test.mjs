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
    const prior = src.split('\n').filter(l => !l.includes('Audio-first performance inside AA1')).join('\n');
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
    for (const step of ['Believe','Care','Want','Build','Withhold','Rewrite'])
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
