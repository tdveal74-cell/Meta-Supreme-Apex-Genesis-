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
    const row = {Topic:'fixture', channel:show, show, tagline:'fixed', tagline2:'fixed', id:'sample'};
    const run = () => Function('$','$json',src)(() => ({first:()=>({json:row})}), row)[0].json;
    const out = run();
    assert.deepEqual(run(),out);
    const body = out.body ?? out.claudeBody;
    assert.equal(body.system.split('Storytelling inside AA1:').length,2);
    for (const step of ['Believe','Care','Want','Build','Withhold','Rewrite'])
      assert.ok(body.system.includes(step + ':'));
    assert.equal(body.system.includes('documented receipt'),show === 'NCO');
    assert.equal(body.system.includes('visible next action'),show === 'TQO');
    assert.equal(body.messages.length,1);
    assert.equal(body.messages[0].role,'user');
    assert.ok(!body.messages[0].content.includes('Storytelling inside AA1:'));
  });
}
