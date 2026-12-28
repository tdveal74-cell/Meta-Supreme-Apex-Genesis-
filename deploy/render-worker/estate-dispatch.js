'use strict';
const crypto = require('node:crypto');
const fs = require('node:fs');
const path = require('node:path');

const BROKER = 'https://n8n.editforge.online/webhook/estate-worker-redeem-v1';
const READS = new Set(['probe', 'loudnorm_measure', 'silence_detect', 'scan_drop', 'read_text',
  'exists', 'psnr', 'ending_verify', 'align_script', 'artifact_stat']);

function held(message, statusCode = 409) {
  return Object.assign(new Error(message), { statusCode });
}

function canonical(value) {
  if (Array.isArray(value)) return '[' + value.map(canonical).join(',') + ']';
  if (value && typeof value === 'object') {
    return '{' + Object.keys(value).sort().map(k => JSON.stringify(k) + ':' + canonical(value[k])).join(',') + '}';
  }
  return JSON.stringify(value);
}

function hash(value) { return crypto.createHash('sha256').update(canonical(value)).digest('hex'); }

// Follow aliases of existing files or parents, including an output not yet created.
function resolvedPath(file) {
  let parent = file;
  const remainder = [];
  while (!fs.existsSync(parent) && path.dirname(parent) !== parent) {
    remainder.unshift(path.basename(parent));
    parent = path.dirname(parent);
  }
  return path.join(fs.realpathSync(parent), ...remainder);
}

function isEstatePath(value, root) {
  if (typeof value !== 'string' || value.length > 4096 || !value || value.includes('\0') || /^[a-z]+:\/\//i.test(value)) return false;
  const abs = path.resolve(root, value);
  const rel = path.relative(resolvedPath(root), resolvedPath(abs));
  if (rel.startsWith('../') || path.isAbsolute(rel)) return false;
  if (/^(?:graphics|masters|thumbs|recovered|conformed|assembled|audio)\/(?:ep[0-9]{2,3}|s[0-9]{2}e[0-9]{2})(?:[_.\/-]|$)/i.test(rel)) return true;
  if (rel === 'memory/performance.jsonl') return true;
  return /^(?:drop|micro|repair)(?:\/|$)|^(?:artcraft_ep\d|codex_ep\d|gauntlet_sh\d|repair[-_]|review[-_].*sh\d|tsws(?:[-_/]|$))|(?:^|\/)(?:tsws(?:[-_/]|$)|sh\d{3}(?:[_.\/-]|$))/i.test(rel);
}

function hasEstateAsset(value, root) {
  if (!value || typeof value !== 'object') return false;
  if (Array.isArray(value)) return value.some(x => typeof x === 'string' ? isEstatePath(x, root) : hasEstateAsset(x, root));
  return Object.entries(value).some(([k, v]) => {
    if (v && typeof v === 'object') return hasEstateAsset(v, root);
    if (['label', 'summary', 'text', 'content', 'caption', 'description', 'url'].includes(k)) return false;
    return typeof v === 'string' && isEstatePath(v, root);
  });
}

function routeFor(payload, root) {
  if (payload.type !== 'fs_ops') return 'render-worker.jobs';
  for (const op of payload.params?.ops || []) {
    if (typeof op.path !== 'string') continue;
    const abs = resolvedPath(path.resolve(root, op.path));
    const dest = path.relative(resolvedPath(root), abs);
    if (dest.split(path.sep).includes('.done') && !dest.startsWith('micro/drop/')) {
      return 'render-worker.final';
    }
  }
  return 'render-worker.jobs';
}

function needsGrant(payload, root) {
  if (payload.estate_dispatch != null) return true;
  if (READS.has(payload.type)) return false;
  return process.env.ESTATE_REQUIRE_ALL_EFFECT_GRANTS === '1' || payload.type === 'tsws_repair' || hasEstateAsset(payload.params, root);
}

async function redeem(payload, root, fetchFn = fetch) {
  if (!needsGrant(payload, root)) return;
  const cap = payload.estate_dispatch;
  if (!cap || typeof cap.ticket !== 'string' || !/^[a-f0-9]{64}$/.test(cap.ticket) ||
      typeof cap.work_key !== 'string' || !cap.work_key || cap.work_key.length > 128) {
    throw held('A current estate dispatch grant is required. Resume this work through its owner.');
  }
  const wire = { ticket: cap.ticket, work_key: cap.work_key, route: routeFor(payload, root),
    body_sha256: hash({ type: payload.type, params: payload.params || {} }) };
  try {
    const response = await fetchFn(BROKER, { method: 'POST', headers: { 'content-type': 'application/json' },
      redirect: 'error', signal: AbortSignal.timeout(8000), body: JSON.stringify(wire) });
    if (!response.ok) throw held('Estate dispatch is held. Inspect the owning run before retry.', response.status === 409 || response.status === 403 ? 409 : 503);
    const ack = await response.json();
    if (ack.consumed !== true || ack.work_key !== wire.work_key || ack.route !== wire.route ||
        ack.body_sha256 !== wire.body_sha256) throw held('Estate dispatch receipt mismatch.', 503);
  } catch (e) {
    if (e.statusCode) throw e;
    throw held('Estate dispatch could not be confirmed. Inspect the owning run before retry.', 503);
  }
}

async function artifactStat(file) {
  const fd = await fs.promises.open(file, 'r');
  try {
    const before = await fd.stat({ bigint: true });
    if (!before.isFile() || before.size <= 0n) throw held('Artifact must be a nonempty regular file.');
    const digest = crypto.createHash('sha256');
    for await (const chunk of fd.createReadStream({ autoClose: false })) digest.update(chunk);
    const after = await fs.promises.stat(file, { bigint: true });
    for (const key of ['dev', 'ino', 'size', 'mtimeNs', 'ctimeNs']) {
      if (before[key] !== after[key]) throw held('Artifact changed during verification.');
    }
    return { bytes: Number(before.size), sha256: digest.digest('hex') };
  } finally { await fd.close(); }
}

function guardMarker(payload, spec, root, safePath) {
  if (!needsGrant(payload, root)) return;
  const isMarker = file => resolvedPath(safePath(file, 'marker')).split(path.sep).includes('.done');
  if (payload.type !== 'fs_ops') {
    if (typeof payload.params?.output === 'string' && isMarker(payload.params.output)) {
      throw held('Completion markers require a verified fs_ops transaction.');
    }
    return;
  }
  const ops = payload.params.ops;
  const markers = ops.filter(o => isMarker(o.path));
  if (!markers.length) return;
  const review = payload.params.estate_review;
  if (markers.length !== 1 || !['touch', 'write'].includes(markers[0].op) ||
      path.basename(resolvedPath(safePath(markers[0].path, 'marker'))) !== '.done' ||
      !review || typeof review.marker !== 'string' ||
      safePath(markers[0].path, 'marker') !== safePath(review.marker, 'review marker') ||
      typeof review.proof?.uri !== 'string' || !review.proof.uri.startsWith('worker-file:/') ||
      !/^[a-f0-9]{64}$/.test(review.proof.version || '') || !review.key) {
    throw held('Completion marker requires exact output and review evidence.');
  }
  const file = safePath(review.proof.uri.slice('worker-file:/'.length), 'verified artifact');
  if (ops.some(o => resolvedPath(safePath(o.path, 'target')) === resolvedPath(file))) {
    throw held('A completion transaction cannot modify its verified artifact.');
  }
  const native = spec.native;
  spec.native = async () => {
    const current = await artifactStat(file);
    if (current.sha256 !== review.proof.version) throw held('Completion held: artifact changed after verification.');
    return native();
  };
}

module.exports = { routeFor, redeem, guardMarker, canonical, hash, needsGrant, artifactStat };
