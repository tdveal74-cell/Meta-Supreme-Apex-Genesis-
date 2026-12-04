# NCO Forge GCSS-Army content calendar v2: what was built and how it was checked

Status record for pull request #507 on `claude/happy-goldberg-ioo7uy`, written 2026-12-02 at 1656Z, the stamp in its name. It follows the 12-week supply room plan merged in #505 and supersedes that plan's section 3 calendar table only. Nothing here was rendered, published or spent, and no n8n row or workflow was changed.

## The ask

Tee, verbatim: "I want to pivot NCO forge content to how to use GCSS-Army SAP/ERP properly. I use to train soldiers on it when the system got published for Northrop Grumman. Create a content calendar plan on GCSS-Armu with practical working application examples for m each long form video."

## What was built

Two files in `docs/nco-forge/gcss-army-series/`:

1. `NCO_FORGE_GCSS_CONTENT_CALENDAR_v2_2026-12-02.md`. A dated 36-week calendar, long-form every Tuesday from a proposed 2027-01-05. Weeks 1 to 12 are the v1 supply room episodes. Weeks 13 to 36 are 24 new briefs in six playlists: hand receipts, fault to fix, dispatch and services, property loss, the leader's picture and working faster, ending on a motor pool capstone. Every one of the 36 long-forms has a worked application example: Case A worked on fictional TRN Co. records to a decision and a status update, and a Case B that changes one fact and changes the decision. The file also holds a Shorts slate, production gates with budgets and kill conditions, a reserve bench, pipeline fit, compliance and the rulings list.
2. `GCSS_ARMY_FACTS_ADDENDUM_2026-12-02.md`. The evidence base for weeks 13 to 36, generated from the research output so nothing was retyped. Five public-source domains: property book, maintenance, navigation and leader reports, audience, and compliance. 320 facts, each re-checked by an independent agent that saw the claim and evidence but not the researcher's reasoning: 231 confirmed, 13 corrected, 57 unsettled (the source could not be re-read, mostly army.mil, gcss.army.mil and reddit.com blocking automated reads), 1 refuted and dropped, 18 not re-checked.

## How it was checked

1. Scripted checks on both files, run after every change: no em or en dash and no curly quote; no banned word in the calendar's prose; every fact ID the calendar cites exists, and every stated grade matches the re-check result (164 IDs, 200 grade statements, 0 mismatches at the last run). The fact-trace checker was mutation-tested: three planted grade errors were all caught.
2. A fresh critic in its own worktree at e981b09 raised 17 findings.
3. Six independent verifiers, each in its own worktree at e981b09 and told to refute, confirmed 10 findings in full and 7 in part. None was refuted.
4. Fixes landed in d902947. Three more verifiers at that commit confirmed all 17 fixed, recomputed every date and the service-window arithmetic clean, and found six smaller problems the fixes had introduced.
5. Those six were fixed in fb031ed. One more verifier confirmed five; the sixth, an episode list in section 8, was wrong (it named Episode 17 and missed 18). The list was then derived from the Fallback lines by script and corrected in the commit that carries this doc.

## Independently verified findings

The findings that changed the deliverable, each confirmed by a verifier that was not given the finder's reasoning:

- The face-on Shorts canon requires "a real screen recording of the tool being taught, never a staged screen" on top. For GCSS-Army that conflicts with the instructor skill and AR 530-1's photograph rule. The calendar now states a mock-record exception, and it is a ruling.
- The plan assumed Tee can check screens at a CAC terminal. Nothing confirms he holds current GCSS-Army access, so section 8 now carries a "who verifies" contingency, and it is a ruling.
- Verify batches as first written left the second to fourth episodes of each playlist locking after their playlist's batch closed. Gates now run per playlist.
- Episode 20 offered issuing a part the mechanic never used, which records it as consumed while it sits on the shelf. Removed.
- Episode 22's next-due dates missed the 2028 leap year. Corrected to 29 February 2028 and 14 April 2028.
- Episode 35's Case B did not change the decision. The ready episode on asking for help without posting a screen took the slot, and the old one moved to the reserve bench.
- The addendum's PB bottom line said a sensitive item loss goes to AR 15-6 "instead of a FLIPL". The verifier read AR 735-5 para 7-3c(12): the FLIPL stays mandatory, and AR 15-6 replaces only the financial liability officer's investigation.
- The `nco_content` table held 56 rows at 15:04 UTC: 25 Idea, 15 Scripted, 14 Published, 1 Error and 1 Archived. That is 41 rows in Idea, Scripted or Error. An earlier figure of 40 given in the session was wrong. "Archived" is not one of the seven statuses in Tee's profile; recorded only.

## Not verified

- About 60 research facts stay unsettled because the verifiers could not reach the source again. Each is marked in the addendum, and the calendar never states one on camera as settled.
- Search volume for every title is unmeasured. The vidIQ account showed 0 credits when checked on 2026-12-02, renewing 2026-12-17.
- Army Directive 2026-17, Optimizing Digital Media (30 Jun 2026), was found linked from a policy banner and not read.
- Tee's 2026-12-01 production direction is cited from the session notes, not from a repository file.
- CI: the PR's open event ran CI on e981b09, which passed. Pushes of d902947 and fb031ed created no Actions run as of 1656Z. Whether the push carrying this doc starts one is recorded in the PR.

## DEVON RECEIPT

```text
AREA: NCO
TYPE: SYS_OPS
ARTIFACT: docs/devon/SYS_OPS_nco-forge-gcss-calendar-v2_v1_2026-12-02-1656.md
DATE: 2026-12-02
DECISIONS: None ruled yet. Eleven rulings are listed in calendar section 11 and go to Tee on cards: start date, who verifies, the 41 queued NCO rows, Shorts count, the Shorts screen exception, production route, independence wording, an ATLP review, naming Northrop Grumman, the career bridge episode, and the skill's disclosure line.
FINDINGS: 36-week calendar with a worked Case A and a one-fact Case B for every long-form; 320 researched facts re-checked (231 confirmed, 13 corrected, 57 unsettled, 1 refuted, 18 not re-checked); critic findings 17, all confirmed by verifiers and fixed; Shorts canon conflicts with fictional records; Tee's CAC access unconfirmed; nco_content holds 41 open rows and one Archived status.
OPEN: The eleven rulings; voice-clone consent record before Episode 1; read Army Directive 2026-17; official DA Pam 750-1 paragraph check before the maintenance batches; re-score titles after vidIQ renews; CI run on the PR head.
STATUS: Written, scripted checks clean, critic findings fixed and re-verified; PR #507 open as a draft; not merged.
TOKEN: dcp_claude_f18d1fd0d3e6a354456d28bfbbe62973b702de8f
```
