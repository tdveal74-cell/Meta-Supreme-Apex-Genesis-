# Claude detox audit: what was applied

Observed 2026-12-01, about 06:00 to 10:57 UTC. This records what one session changed after Tee's detox audit and what it left open. It is a status record, not proof that any lane ran. The audit page is https://claude.ai/artifact/YC2RuAnqGrZx5fZr7byjJf (private to Tee).

## What changed

Repository, three merged pull requests:

1. PR #498, merged as d6cad32. Steward skill fix, 11 stale root docs moved to docs/archive, docs/devon/INDEX.md and its builder, the gate now covers Remote Desktop Commander file reads, the graphify entry left .mcp.json, and the vault key live_base became retired_airtable_base in both copies.
2. PR #499, merged as e7e571a. CLAUDE.md went from 114,151 bytes to 35,866. The removed text is verbatim in docs/reference.
3. PR #500, merged as a912007. deploy-readback went from 45,595 bytes to 8,519 and tsws-shot-prompt from 44,700 to 7,632, each with reference files.

The session's own measurement, not re-run by the critic: the full local suite passed on each branch before its push, 10,088 passed and 2 skipped each time.

n8n workflow TQO FINAL V5 (qEkGOUsNyVaRAmm6), two publishes, each ruled by Tee on a card:

1. Version 9e6f3e5e-7e71-4636-835e-33356864d040, created 09:05:59 UTC. All 15 Airtable HTTP nodes were replaced with data table nodes on the mirror tables in project qbrcjkbIoorbwot6. The same version added shim and unpack Code nodes, two IF nodes (Rules: Skip Write? and Gumroad: Has Offer?), set executeOnce on Family: Stamp Episode and changed the return line of six fold Code nodes. The live workflow holds no node, credential or URL for Airtable; the word survives only in comments, field names and notes.
2. Version ce85ee87-d852-4271-8ae8-e5b475c08773, 10:27 UTC. The analytics lane had three breaks: Analytics: Extract Video IDs read a records key off a raw table node that has none, Analytics: Build Performance Rows read meta off the YouTube response, and Comments: Classify and Route looked for comment items on the wrong input. Each now reads the node that holds the data and throws on a wiring fault. Two nodes were added in front of Ideas: Upsert (Ideas: Only New Topics and Ideas: Create Only Gate) so idea filing only creates a topic that does not exist and never resets a status. Read back after publish: versionId equals activeVersionId, active, 332 nodes, 12 triggers.

Rollback for the second publish is version 9e6f3e5e. There is no rollback target for the first: the version before it, ecd78886-1429-4dda-b2df-82f7c870281b, is no longer in workflow history, which held 8 versions at 11:00 UTC, the oldest from 08:52 UTC. Going back to Airtable nodes would mean rebuilding them.

n8n stores no publish time, and the version names in history still say draft ("draft, not published" on ce85ee87, "Draft only, not published" on 9e6f3e5e). Both are published; read activeVersionId, not the name.

Scheduled tasks: three deleted (Hostinger stock watch, Oracle ARM hunt, Avatar Content Run), three disabled (DEVON Mirror Read, DEVON weekly sweep, Supreme Trader), five moved to Sonnet, one created (Claude detox recheck, 1st and 15th). The Mirror Read, weekly sweep and Morning Briefing prompts now tell the task never to read or write Airtable, and the sweep is read only. All three tasks still have the Airtable connector attached, so the prompt is the only barrier until Tee removes it in the routines screen.

Other: 29 old cloud sessions archived, and two duplicate artifacts deleted after a byte comparison (one of two identical Creator Studio Layer pages, and DEVON Local Runbook (Copy)).

## Independently verified findings

Each of these was checked by a second agent that was not given the first one's reasoning.

1. The analytics lane ended green at Analytics: Extract Video IDs with zero items on execution 10277 (2026-11-30 10:00 UTC). The first agent reported the same on the 14 runs retained before 10:00 UTC; the critic re-read 10277 and today's 10500 only.
2. The second V5 publish changed only the nodes named above: three Code nodes (jsCode only), two nodes added, three connections added and one removed. No trigger, schedule, disabled flag or credential changed. The first publish was verified against its base version at the time; that base is now pruned, so the comparison cannot be re-run.
3. Railway built none of the three merges on api and scheduler-cron, which still serve 9aeebeb, and presence still serves bf9b7f3 with no record for d6cad32. Every check run on d6cad32 had succeeded by 08:29 UTC, so this is not Railway waiting on CI. Main is not all green: the Automation registry check job fails on e7e571a because two active n8n workflows (WYFKWPWUHZUWL6Q3 and SmOuQAJwzj88SvrK) have no registry row. It has failed on schedule since at least 2026-11-27, before this arc.
4. Vercel devon-soul serves d6cad32 in production. The web project correctly skipped all three.

## Unverified

1. No run of the live V5 version had started by 11:01 UTC. Execution 10500 ran the analytics trigger at 10:00 UTC, between the two publishes, and ended green at Extract Video IDs with zero items like the runs before it; which version it ran on is not recorded. The Gumroad sale path, the publish lane writes and every analytics node past Extract Video IDs are unproven until a real run. The first runs of the live version are today: Daily 6am Script Writer at 11:20 UTC, NCO Tuesday Promote at 12:30 UTC and Repurpose at 14:00 UTC. The analytics lane first runs on it on 2026-12-02 at 10:00 UTC. Yesterday's 11:20 run (10291) errored at Write Script (Gemini) with a 503 from the provider, so an error there today is not by itself evidence against the repoint.
2. Whether the YouTube credential answers and allows comment thread reads is unknown until that run.
3. Railway's own agent refused a deployment of main on all three services with the message "Your trial has expired. Please select a plan to continue using Railway." That is Railway's statement relayed once; the billing state was not read independently. It may explain the missing builds. It is not established.
4. An earlier comment on PR #498 blamed Vercel's environment for a failed web preview. The same build passed on PR #499, so that diagnosis is unproven.

## Open

1. Railway billing is Tee's to check in the dashboard. Until it is resolved, api and scheduler-cron run three merges behind main (9aeebeb, PR #497) and presence runs bf9b7f3 (PR #493). Only PR #498 touched a deployed path, the 9 line vault.py rename.
2. Once the analytics lane runs, it calls the YouTube Data API about 16 times a day and writes to at_tqo_performance, at_tqo_audience_intelligence, tqo_content and nco_content. New Idea rows are read by the 6:20 AM script writer lane, which waits for Tee's pick before scripting.
3. Rulings not yet asked, found on the analytics lane: comment fetch takes the first 15 rows in table order, so NCO comments are never read; Analytics: Write Performance is a plain insert, so a same day rerun duplicates rows; a refused comment call on every video still ends green.
4. Still Tee's by hand: foreign account plugins, broken and unused connectors, connector trimming on tuned tasks, the profile corrections, and 17 cloud sessions waiting on him.
5. None of the three rewritten tasks carries the n8n VPS connector, and no tool here can add it.

## Update, 2026-12-01 about 14:35 UTC

Railway. Tee paid the Railway bill. A fresh deployment of main (326faa9, PR #501) then succeeded on all three services: api 58d48fb3 at 11:26 UTC, scheduler-cron 087a80de at 11:30 UTC, presence 84935292 at 11:25 UTC. The api health endpoint answered 200 at 11:33 UTC; it reports no commit, so the commit rests on Railway's deployment records. Railway had also created its own automatic deployment rows for the PR #501 push at 11:20:58 UTC, the first for any push that day. The expired trial fits as the cause of the missed builds; it is not proven. Open item 1 above is closed.

First runs of the live V5 version. Three scheduled runs read, none touched a node changed that day:

1. 10514, Daily 6am Script Writer, 11:20 UTC: error at Write Script (Gemini), HTTP 503 "model is currently experiencing high demand", after the node's five retries. The request body is byte identical to the previous day's failed run 10291 on the same row (row 3, "Your Commander Is Wrong. What Do You Do?"). A provider refusal, not the repoint. The script writer lane was already on data tables before that day.
2. 10525, NCO Tuesday Promote, 12:30 UTC: success, ended at Get Oldest Released Script with no row, the same as the previous Tuesday's run 9231.
3. 10537, Repurpose, 14:00 UTC: success, ended at Repurpose: Due Slots with no row, the same as 10313.

So none of the 34 nodes added or changed that day has run yet. Unverified item 1 above stands, and the first runs that exercise them are the analytics lane on 2026-12-02 at 10:00 UTC, a Gumroad sale, and the publish and repurpose lanes once a row is due.

## DEVON RECEIPT

TOKEN: dcp_claude_f18d1fd0d3e6a354456d28bfbbe62973b702de8f
AREA: Systems
TYPE: SYS_OPS
ARTIFACT: docs/devon/SYS_OPS_claude-detox-audit-applied_v1_2026-12-01-1057.md
DATE: 2026-12-01
DECISIONS: Tee ruled on cards: repoint V5 off Airtable and publish; guard idea filing then publish the analytics fix; delete both duplicate artifacts; deploy main to all three Railway services (refused by Railway).
FINDINGS: Analytics lane dead at Extract Video IDs with three breaks; Railway built none of three merges; Railway reports an expired trial.
OPEN: First run of the 34 changed V5 nodes; no rollback for the repoint; script writer row 3 failing on a Gemini 503 two days running; three analytics lane rulings; manual account cleanup.
STATUS: applied and read back; Railway on main since 11:30 UTC; changed V5 nodes not yet run
