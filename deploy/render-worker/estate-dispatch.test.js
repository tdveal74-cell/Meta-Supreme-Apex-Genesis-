'use strict';
// Synthetic filesystem and broker. Never start a render or contact an external service.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const test = require('node:test');
const { routeFor, artifactStat, canonical, hash, needsGrant, redeem, guardMarker } = require('./estate-dispatch');
const J = require('./jobs');
const fixtureRoot = fs.mkdtempSync(path.join(os.tmpdir(), 'estate-worker-'));
test.after(() => fs.rmSync(fixtureRoot, {recursive:true,force:true}));
J.setRoot(fixtureRoot);
fs.mkdirSync(path.join(fixtureRoot, 'drop/EP01'), {recursive:true});
const cap = { ticket: 'a'.repeat(64), work_key: 'tsws/worker/fixture' };
const sample = {type:'fs_ops',params:{ops:[{op:'write',path:'drop/EP01/test',content:'sample'}]}};

test('native operations protect TSWS paths and aliases without blocking co-tenants or readback', () => {
  fs.symlinkSync('drop/EP01', path.join(fixtureRoot,'alias'));
  assert.equal(needsGrant(sample,fixtureRoot),true);
  assert.equal(needsGrant({type:'fs_ops',params:{ops:[{op:'touch',path:'alias/new'}]}},fixtureRoot),true);
  assert.equal(needsGrant({type:'tsws_repair',params:{}},fixtureRoot),true);
  assert.equal(needsGrant({type:'exists',params:{path:'drop/EP01/test'}},fixtureRoot),false);
  assert.equal(needsGrant({type:'acx_node_assemble',params:{output:'acx/node01/out.mp4'}},fixtureRoot),false);
  assert.equal(needsGrant({type:'take_patch',params:{output:'hf/tqo/ready.mp4'}},fixtureRoot),false);
});

test('one broker redemption before two concurrent submissions, no automatic replay', async () => {
  const payload = {...sample,estate_dispatch:cap};
  let redeemed = false;
  const broker = async(url, options) => {
    assert.equal(url, 'https://n8n.editforge.online/webhook/estate-worker-redeem-v1');
    assert.equal(options.redirect,'error');
    const wire=JSON.parse(options.body);
    assert.equal(wire.body_sha256,hash(sample));
    assert.equal(wire.route,'render-worker.jobs');
    if (redeemed) return {ok:false,status:409};
    redeemed=true;
    return {ok:true,json:async()=>({...wire,consumed:true})};
  };
  const runs=await Promise.allSettled([redeem(payload,fixtureRoot,broker),redeem(payload,fixtureRoot,broker)]);
  assert.equal(runs.filter(x=>x.status==='fulfilled').length,1);
  assert.equal(runs.find(x=>x.status==='rejected').reason.statusCode,409);
  await assert.rejects(redeem(sample,fixtureRoot,broker),{statusCode:409});
  await assert.rejects(redeem(payload,fixtureRoot,async()=>({ok:true,json:async()=>({consumed:true})})),{statusCode:503});
  await assert.rejects(redeem(payload,fixtureRoot,async()=>{throw Error('fixture disconnected')}),{statusCode:503});
});

test('hash and marker verify the exact bytes again immediately before native mutation', async () => {
  const file = path.join(fixtureRoot,'drop/EP01/master.mp4');
  fs.writeFileSync(file, 'fixture, not a real video');
  const proof = await J.JOBS.artifact_stat.build({path:'drop/EP01/master.mp4'}).native();
  assert.deepEqual(proof, await artifactStat(file));
  const marker = 'drop/EP01/.done';
  const input = {type:'fs_ops',params:{ops:[{op:'touch',path:marker}],estate_review:{
    marker,key:cap.work_key,proof:{uri:'worker-file:/drop/EP01/master.mp4',version:proof.sha256}}}};
  let spec = J.JOBS.fs_ops.build(input.params);
  guardMarker(input,spec,fixtureRoot,J.safePath);
  fs.writeFileSync(file,'changed after approval');
  await assert.rejects(spec.native(),/changed after verification/);
  assert.equal(fs.existsSync(path.join(fixtureRoot,marker)),false);
  assert.throws(()=>guardMarker({type:'fs_ops',params:{ops:[{op:'mkdir',path:marker+'/child'}]}}, {},fixtureRoot,J.safePath),/evidence/);
  assert.throws(()=>guardMarker({type:'http_download',params:{output:marker}}, {},fixtureRoot,J.safePath),/transaction/);
  fs.writeFileSync(file,'fixture, not a real video');
  await spec.native();
  assert.equal(fs.existsSync(path.join(fixtureRoot,marker)),true);
  assert.throws(()=>guardMarker({...input,params:{ops:input.params.ops}}, {},fixtureRoot,J.safePath),/evidence/);
});

test('digest uses lexical node IDs and nested keys deterministically', () => {
  assert.equal(canonical({'2':2,'11':{'b':false,'a':true}}),'{"11":{"a":true,"b":false},"2":2}');
});

test('server derives final purpose from native marker path even with a misleading project flag', () => {
  const body=dest=>({type:'fs_ops',params:{ops:[{op:'touch',path:dest}],estate_review:{micro:true}}});
  assert.equal(routeFor(body('drop/EP01/.done'), fixtureRoot), 'render-worker.final');
  fs.symlinkSync('drop',path.join(fixtureRoot,'real-episodes'));
  assert.equal(routeFor(body('real-episodes/EP01/.done'), fixtureRoot), 'render-worker.final');
  assert.equal(routeFor(body('micro/drop/test/.done'), fixtureRoot), 'render-worker.jobs');
});
test('strict admission requires a ticket for a generic other-tenant effect but keeps reads', () => {
  process.env.ESTATE_REQUIRE_ALL_EFFECT_GRANTS='1';
  try {
    assert.equal(needsGrant({type:'fs_ops',params:{ops:[{op:'touch',path:'neutral/name'}]}},fixtureRoot),true);
    assert.equal(needsGrant({type:'exists',params:{path:'neutral/name'}},fixtureRoot),false);
  } finally { delete process.env.ESTATE_REQUIRE_ALL_EFFECT_GRANTS; }
});
