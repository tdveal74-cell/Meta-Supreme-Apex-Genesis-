# DEVON TQO/NCO five-tool motion bridge (draft)

This is the estate-side, fail-closed integration planning layer for five upstream video toolkits. It is not a new render worker, a live n8n workflow, or a publishing system.

## Source responsibilities

| Source | Role | Current proof | Approval gate |
| --- | --- | --- | --- |
| Video Shotcraft | 150-shot reference catalog and selected shot recipe | Original Canvas text-mask adaptation rendered in sandbox | Exact Remotion card/demo execution still unverified |
| Video Motion Craft | Finishing of existing footage | Upstream-derived trim script ran on TQO and NCO visual pilots | Preserve original sound/video, review output |
| Motion Lab | Training graphics and thumbnails | Independently authored sample thumbnails | NO vendor code: no public reuse license verified |
| Every Frame Is Code | Deterministic animation and explainers | Headless Chromium Canvas contract exercised | Native toolkit integration not yet verified |
| CineCode | Selective original narrative sequences | Headless Chromium capture contract exercised | Native toolkit integration not yet verified |

Each source is pinned and reviewed in source_registry.json. Only the selector in src/bridge.py is part of this branch.

## Verify the planning gate offline

Run from repository root:

    python3 -m unittest discover -s tools/estate_video_motion/tests -v
    python3 tools/estate_video_motion/src/bridge.py --brand tqo --tool video-shotcraft --content-id TQO-PROOF-001
    python3 tools/estate_video_motion/src/bridge.py --brand nco-forge --tool cinecode --content-id NCO-PROOF-001

Motion Lab must refuse while licensing is unresolved:

    python3 tools/estate_video_motion/src/bridge.py --brand tqo --tool motion-lab --content-id HOLD-001

## What the sandbox media proves

The owner-facing isolated proof package has two 13-second H.264 MP4s, each with five separate capability sections. TQO is 640x360, NCO Forge is 360x640, both 15 fps and 195 frames. In both, the final Motion Lab panel is an ORIGINAL still substitute labeled license hold. Browser scenes are original code following published source contracts, not upstream engines. The Video Motion Craft trim is based on the source script, adapted and executed. All files are synthetic with no owner footage or voice.

The uploaded files and their technical checks are in the independent delivery package in ChatGPT. Video binaries, private owner assets, new paid dependencies, and generated voice assets have not been added to this public GitHub repository.

## Rules preserved

- Existing TQO and NCO Forge render workers, n8n queues, show registry and release gates stay untouched.
- No AI credits, subscriptions, new avatar generations, live Army systems, uploads, or posting.
- Presenter, voice, wardrobe, approved slogan, thumbnail, Anti-Algorithm, and factual-source checks remain mandatory.
- Every source selection is tied to an exact brand and content ID; unlicensed sources fail closed.
- DEVON planning stage is DRAFT_ONLY. A proposed plan cannot auto-run a render or count as completed independent QC.
- Owner must approve release of each video.
- When servers return, reuse the existing worker and stage a separate verified renderer adapter rather than spawning a duplicate worker.

## Status and handoff

**Local adapter + proof package:** produced and technically verified 2026-12-23.

**DEVON GitHub:** draft PR only; CI status must be read for its head SHA. No merge in this package until those checks, code review, and upstream license gates are satisfied.

**Connected VPS devices:** offline at last read. Production install, native five-tool end-to-end execution, real presenter cuts, lip-sync and final release approval are unverified.

**Next evidence required:** install and run the upstream tools on an authorized staging worker using exact pinned sources, avoid any Motion Lab code until licensed, render one existing TQO and one NCO Forge footage-based test with audio, inspect full playback and frame samples, then resolve blockers with independent QC before routing to final approval.
