# NCO Forge GCSS-Army calendar v2: Tee's twelve rulings and what they changed

Status record for pull request #507 on `claude/happy-goldberg-ioo7uy`, written 2026-12-07 at 0122Z, the stamp in its name. It follows `SYS_OPS_nco-forge-gcss-calendar-v2_v1_2026-12-02-1656.md`, which recorded the build and its checks with every ruling still open. Nothing here was rendered, published or spent, and no n8n row or workflow was changed.

## The rulings

Tee answered every ruling on inline multiple-choice cards on 2026-12-07, after saying in chat: "all rulings on inline cards multiple choice".

1. **Start date:** Tuesday 2027-01-12, one week later than the 2026-12-02 draft.
2. **Who verifies:** live checks on an SAP training system only. In his words on the card: "no live checks and l don't have access anymore but we a solution because I want live checks". On the follow-up card he chose the SAP training system over a current GCSS-Army user.
3. **The 41 open NCO rows:** interleave them monthly beside the GCSS-Army series.
4. **Shorts:** two per long-form, Thursday and Saturday.
5. **Shorts screen:** mock training records on top, as a GCSS-Army-only exception to the face-on Shorts canon.
6. **Production route:** build a GCSS-Army template inside the V5 NCO branch.
7. **Independence wording:** "NCO Forge is independent and not affiliated with or endorsed by the U.S. Army, DoD or the GCSS-Army program office."
8. **ATLP:** email them and launch on the house rule without waiting.
9. **Northrop Grumman:** never named anywhere in the channel's content, including the on-camera background line.
10. **Career bridge:** one standalone episode after week 36, only if live postings match.
11. **Instructor skill:** update its disclosure line to "AI use: Yes".
12. **CI:** dispatch it by hand on the pull request's head, since GitHub started no run for the pushes after the first.

## What changed in the repository

1. `docs/nco-forge/gcss-army-series/NCO_FORGE_GCSS_CONTENT_CALENDAR_v2_2026-12-02.md`. Every schedule date moved one week by script (161 dates); the long-form, Shorts, batch and brief-header dates were then recomputed from 2027-01-12 with no mismatch. Section 8's "Who verifies" splits checks into standard SAP transactions, checked live on the training system, and Army-specific codes (Z and Y codes, /ISDFPS/ screens, roles, Army configuration), which record on each episode's Fallback and are named only as text with their public source. Section 9 records the V5 template route with a 2027-01-02 deadline and a kill condition, and the monthly interleave. Section 10 carries the ruled independence wording, the Northrop Grumman rule and the ATLP decision. Section 11 lists the rulings, section 12 the new open items, and a conditional week 37 holds the career episode.
2. `docs/nco-forge/gcss-army-series/NCO_FORGE_GCSS_SERIES_PLAN_v1_2026-12-02.md`. Both independence placeholders carry the ruled wording. Section 5 step 8 names the AI use setting. Section 6 marks the independence and Northrop Grumman items ruled. The twelve-week table points to the dated calendar.
3. `docs/nco-forge/gcss-army-series/nco-forge-gcss-instructor/SKILL.md`, the repository copy. Northrop Grumman is never named, the background line is the ruled "I trained Soldiers on GCSS-Army during its fielding.", the independence statement is the ruled wording, and the disclosure step names the AI use setting. The synced account copy of the skill is separate and was not changed; Tee updates it.
4. `docs/devon/TQO_CANON_face-on-shorts-format_v1_2026-10-31.md`. A dated note records the GCSS-Army exception and points to the calendar. Nothing above the note changed.
5. `docs/nco-forge/gcss-army-series/ATLP_EMAIL_DRAFT_2026-12-07.md`. The email for Tee to send from his own account, signed "SFC (Ret.)" per calendar section 10 item 6.

## Checked after the rulings

An independent verifier in its own worktree at 84bbca4 checked each ruling against the files. It recomputed every date clean (37 long-form rows, 37 Shorts rows, 10 batch rows, 24 brief headers), counted the 161 moved dates, found no dash or curly quote, and confirmed the receipt shape. It also reported nine places that still read as before the rulings. Eight held up and were fixed in 06691c4: a contractor-trainer phrase in the skill, the skill's independence line, two section 1 and 2 sentences, live-system verify wording in two briefs and the Tiles reserve row, a conditional heading over the Shorts gates, and the career row still on the reserve bench, whose evidence and conditions now sit under the section 4 table. The v1 Episode 1 background line and the ATLP signature were brought to the same rulings. The ninth was wrong: it said the Thursday and Saturday days were never ruled, but the option Tee picked named both days. The verifier never saw the card text, and the edit it prompted was reverted after the card text was read back from the session.

A second round at 742c773 ran three verifiers on those fixes and a fresh critic over the whole change, and every finding went to its own refuting verifier. Confirmed and fixed in the next commit: about twenty brief verify lines still read as live GCSS-Army checks, so section 5 now opens with the reading rule; v1's Episode 1 rundown spoke ZPROSTAT and ZEDF as flat fact over a mock selection screen, so it now names them as published with their sources and shows no Z screen; Episode 1's estimated ship date now falls after its render and its receipt dates in the days just before, and Episode 12 points to Episode 13; the Shorts publish gate now carries the compliance lines; the skill's description now says "widescreen long form", clearing a word on the banned list; section 12 gained the week 37 postings re-pull and the remaining v1 date moves; and the Northrop Grumman ruling now says its scope, the channel's content, which is what the card asked. Refuted or not needed: the critic's claim that section 11 added terms Tee never ruled (the card descriptions carried them; the one concrete date the plan chose is now labelled as the plan's).

A third round at 2dbb03c confirmed those fixes against the files and the card text, and its verifiers found five smaller items, fixed in the commit after it: v1's definition of a verify line and its Goods Recipient check now follow the ruling; Episode 1 now says GCSS-Army times are reported in GMT, as the instructor skill requires; v1's week 12 row points to Episode 13; the rule for fictional dates now says which fall after the render and which before it; and section 11 marks week 37 as the plan's placement.

A fourth check at e98f39b held all seven of its claims and confirmed two small items in v1 Episode 1, fixed in the commit after it: Record 5's time column no longer states GMT as fact on screen, and Episode 1's verify line now agrees with its before-recording list. v1's other verify lines rely on the reading rule at the top of its section 4.

## Not done here

- The V5 GCSS-Army template is not built. It is an n8n change with its own pull request and a publish ruling.
- No SAP training system has been chosen; provider and cost are unresearched.
- The monthly leadership slot and the order of the 41 rows are not set; both are gated n8n edits.
- The ATLP email is drafted, not sent.
- The voice-clone consent record, the reading of Army Directive 2026-17, and the official DA Pam 750-1 check stay open from the 2026-12-02 record.

## DEVON RECEIPT

```text
AREA: NCO
TYPE: SYS_OPS
ARTIFACT: docs/devon/SYS_OPS_nco-forge-gcss-calendar-v2-rulings_v1_2026-12-07-0122.md
DATE: 2026-12-07
DECISIONS: Tee ruled on cards: start Tuesday 2027-01-12; live checks on an SAP training system only, as he no longer has GCSS-Army access; interleave the 41 open NCO rows monthly; two Shorts per long-form; mock records on top as a GCSS-Army-only Shorts exception; build a GCSS-Army template inside the V5 NCO branch; independence wording without Northrop Grumman; email ATLP and launch anyway; never name Northrop Grumman; career episode as a conditional week 37; skill disclosure line to AI use; dispatch CI by hand.
FINDINGS: Army-specific codes (Z and Y codes, /ISDFPS/ screens, roles) cannot be checked live under the ruling and record on each episode's Fallback; 161 schedule dates moved one week and were recomputed clean.
OPEN: Build and test the V5 GCSS-Army template by 2027-01-02; choose an SAP training system before 2026-12-22; Tee sends the ATLP email; set the monthly leadership slot (gated); update the account copy of the skill; voice-clone consent record; Army Directive 2026-17; official DA Pam 750-1 check.
STATUS: Rulings applied in the repository; PR #507 awaits a CI run on its head before merge.
TOKEN: dcp_claude_f18d1fd0d3e6a354456d28bfbbe62973b702de8f
```
