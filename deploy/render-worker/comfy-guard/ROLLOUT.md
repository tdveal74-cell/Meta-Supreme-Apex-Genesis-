# Direct worker rollout

## Pinned services

| Host | Service under review | Verified baseline | Normal read path |
| --- | --- | --- | --- |
| srv1936193 | tsws-render-worker.service, /opt/tsws-render-worker | server.js 9994622694616247321d7f3527821d8e1623c03c91790dc07b572198dc364398, jobs.js 06ca96a3706ddea99749ee577a6be3ba54d307f4989c6f7b207513f01e7f72f7 | GET /health, /jobs and /files |
| srv1936199 | comfyui-tsws.service, /opt/comfyui-tsws/ComfyUI | commit 87ed5a0, server.py 6e3614c753c95b037e57e25dfc2de979de70136baad2a3abb5d2d32aaf05281e | GET /history and /view |

Comfy uses one handler for POST /prompt and POST /api/prompt. The candidate checks the submitted graph before queuing and receives the broker receipt after graph validation. The worker checks grants before building a protected job because some job builders create output directories. The grant is consumed at the central broker before either service queues work. A subsequent failure or timeout requires inspecting the original owner, job and destination. A dispatch receipt grants a specific operation. A fresh review and decision belong to Tee.

## Admission and proof

A protected submission includes estate_dispatch containing work_key and ticket. The broker binds a one-use ticket to route and SHA-256 of the canonical JSON body. Render jobs hash type and params. Comfy hashes prompt and accepts client_id for routing. See the cross-language fixture for the number, string and key ordering rules. Inputs must use interoperable finite JSON numbers. Keep bearer credentials, tickets and broker payloads out of receipts.

Native job classification covers tsws_repair and recognized estate paths, including the drop, micro and repair trees. The five SH070 lanes use the TSWS node classes and named shot paths. Generic Comfy graphs referencing SH### and TSWS-prefixed input or output names are also covered. Untagged generic work on shared storage can be indistinguishable across shows. A copied file with a neutral name or a generic text-only graph cannot be reliably assigned to a show by its payload. These providers also host legitimate TQO or ACX workloads.

artifact_stat hashes the actual nonempty file while checking identity and modification time before and after the read. Before a protected fs_ops .done write, the worker repeats the read and compares it with the approved SHA-256. A different or empty file holds the write. A worker job status of done reports execution only.

## Coordinated cutover and reversal

1. Record affirmative owner decisions for the broker, n8n definitions and affected service changes. Read current active workflow IDs and compare current worker source digests with this record. Check broker TLS and exact response contract using a synthetic proof-only grant.
2. Stage the guard-aware caller definitions and broker before service enforcement. Defer traffic cutover until the TSWS adapters emit the new dispatch field. Inspect worker and Comfy queues for running/waiting jobs. Use the service's normal maintenance window and permit in-flight work to finish.
3. Save copies of precisely the live files being changed and record owners, modes and hashes. Deploy node source/modules together. Use build_candidate.py on the recorded Comfy source and install its generated candidate and estate_comfy_dispatch.py together beside server.py. Check Python syntax with the service interpreter. Read back files after normal service restart. Service changes do not render or approve media.
4. Use isolated synthetic media and test-only approval data first. Verify missing grant, stale evidence, duplicate submission, exact-grant admission, unchanged reads, native digest and unaffected co-tenant input classification. Never run a paid prompt as a health check. For native tests use npm test in a copied worker tree and python -m unittest in comfy-guard.
5. To reverse, stop new affected submissions, reconcile all in-flight receipts and wait for pending jobs to drain, restore the exact previous file set, restart the two separately and verify original hashes and reads. Roll back the caller routes before removing the broker. Preserve dispatch and review history. A restart can erase native in-memory job/prompt state; reconcile the actual destination before any repeat.

## Remaining generic ingress migration

Inventory submission credentials and consuming clients for both native and /api aliases, including direct GUI, automation and host-local tooling. Inventory the two listeners on the Comfy host (loopback and container bridge) and the operator's proxy path. Classify principals by verified project ownership. Configure distinct authenticated project ingress and storage namespaces or require a broker grant on every enqueue. Restrict raw socket access to that ingress after all legitimate clients have migrated. Exercise a test from every registered principal, including a neutral filename and a generic graph through each alias. A user-controlled brand field, node name, inferred file prefix or a proxy protecting only the public hostname cannot certify this migration. Record owner, evidence and rollback for every affected client. Proceed with migration and worker restarts only under the matching scope and publication approval.

## Presenter bridge

srv1936199 runs tqo-hf-bridge.service from /opt/tqo-hf-bridge/app.py, SHA-256 b33fcc29df0a32529215e867a9c97c3d6efc93b05654f56f287417a31aa364a1. The bridge uses the Comfy virtual environment. Before any new /avatar/jobs submission queues work, the candidate verifies the exact request and redeems the avatar.submit ticket. Existing jobs with matching request ID and identical inputs are read back. Raw /approve requires the avatar.approve ticket bound to job ID, actual output SHA and approval body. Playback checkboxes and reviewed_by remain on the existing form. The approval-consuming issuer verifies Tee’s decision. Prior links and the revoke endpoint retain their native behavior.

Stage build_avatar_candidate.py output beside estate_avatar_dispatch.py and estate_comfy_dispatch.py. Check service Python imports in isolation, compare the current pinned digest, drain its native queue, snapshot the current bridge source, deploy the files together, and restore them together for reversal. Back up its SQLite state using the existing backup procedure. Private provider clients with direct access to the backing Hugging Face Space are a separate access boundary.

The generic ingress cutover can use ESTATE_REQUIRE_ALL_PROMPT_GRANTS=1 for Comfy and ESTATE_REQUIRE_ALL_EFFECT_GRANTS=1 for applicable native worker effects. Both options default to scoped operation and require the shared operator's approval and migration of legitimate callers before activation. Native file reads, prior job status and artifact_stat remain usable. The worker derives render-worker.final for a .done destination outside micro/drop from the resolved native path. Its broker issuer requires matching Tee approval. A client-supplied micro flag cannot select the review-only route.

## Private Space provider

The inspected Space mirror at /opt/tqo-hf-space/app.py has SHA 86c6e40e11f332f15e24d84b1b8301c6b88d5a5d1a869f3b7cd3c1de6af94fbb. The normal operator Hugging Face client had no signed-in token when checked. Before publication, compare a fresh authenticated private Space revision and app.py hash to this mirror and inspect the actual API schema and authorized clients. Apply the patch to a separate copy with build_space_candidate.py, ship estate_provider_dispatch.py beside it, and read back both files and the hosted revision. The CPU entry must be the only registered generation method, and it must redeem the exact provider ticket before entering the GPU-decorated function. The byte-preserving audio file and two extra UI inputs change the provider API. Both bridge and provider candidates must be promoted together in a drained window. Preserve the prior provider revision and API for rollback.

A consumed avatar.submit grants one internal continuation. Bridge storage keeps it out of public job metadata. The job takes the continuation once, hashes the uploaded normalized WAV, exact working reference and numeric generation settings, and asks the broker to mint a scoped avatar.generate ticket. The provider compares the received bytes and settings and consumes that ticket before GPU dispatch. A lost broker response, expired ticket or uncertain provider response requires owner reconciliation. An invalid-ticket HTTP smoke can prove refusal without running a render. Positive real GPU use stays subject to its own authorization.

After a new Tee decision, the bridge stores a read-only output snapshot addressed by its SHA-256. The approved download serves that snapshot, including if the working copy changes. Legacy links keep their original recorded decision. They can serve only bytes matching the original verified producer receipt, and are unverified with respect to a new Tee estate card. No historical approval is synthesized.
