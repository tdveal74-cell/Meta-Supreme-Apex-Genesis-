# NCO Forge GCSS-Army: which SAP training system carries the live checks

Status record written 2026-12-07 at 1033Z, the stamp in its name. It follows `SYS_OPS_nco-forge-gcss-calendar-v2-rulings_v1_2026-12-07-0122.md`, which left the SAP training system as an open item due before the Playlist 1 verify batch on 2026-12-22. Nothing here was bought, accepted, deployed, posted or published, and no n8n row or workflow was changed.

## The ask and the research

Tee asked, in chat: "research sap trainiung". The need: a lawful SAP system on which standard transactions (MIGO, MMBE, MB51, MB25, ME5A, ME57, VL06I, VL03N, IQ09, IE02, IE03, the IW and IP series, MI04, MI20, MI24, MI31, SU3, /o, variants, list layouts, spreadsheet export) can be checked live for a monetized teaching series. Army-specific codes are never checked live under his ruling of the same morning.

A workflow (run wf_52795eee-3df, 13 agents, 0 errors) sent six researchers across SAP Learning Hub, Cloud Appliance Library, free trials, third-party access, fit to GCSS-Army, and terms of use. Each domain's facts went to an independent verifier told to refute them, and a completeness critic listed what the decision still lacked. Result: 221 facts, 184 confirmed, 22 downgraded with corrections, 15 unsettled, 0 refuted; the critic closed 12 gaps and left 11 open, 7 affecting the choice. The full record, with every fact, re-check, option and source, is `docs/nco-forge/gcss-army-series/SAP_TRAINING_SYSTEM_FACTS_2026-12-07.md`.

The reply to Tee went through two critic rounds before he saw it: one fresh critic (eight findings), then two critics on separate lenses, facts and fairness (six and seven findings). Each finding was checked against the evidence before it was applied.

What the research found, in short. No lawful route gives a year on an ECC 6 system. The best fit was a paid SAP Learning Hub subscription, about USD 1,300 to 1,500 a year before tax, with S/4HANA practice systems; whether a US individual can buy it is unverified, and its grant covers "internal business operations". A possibly cheaper SAP certification bundle carries 10 practice hours; its price is unconfirmed and its systems are unknown. The only lawful ECC route is the free 30-day IDES EHP8 trial on Cloud Appliance Library, whose terms bar commercial proof of concept and hosting training courses. Third-party "IDES access" rentals failed the legitimacy test: none showed SAP's written authorization, and SAP obtained an ex-parte injunction in New Delhi in December 2023 against one remote-access seller (Likely).

## The rulings

Tee answered on one card on 2026-12-07.

1. **System:** the free 30-day Cloud Appliance Library trial, IDES EHP8 first, over the recommended Learning Hub subscription. The recommendation's case, logged once: one 30-day window reaches at most two batches, the trial terms fit worse on rights, and whether SAP accepts new IDES trials is unsettled.
2. **Order timing:** ask SAP first, and order or accept only after a yes.
3. **SAP trademark line:** none in descriptions.

## Checked after the rulings

The session read four public pages to execute the ruling, recorded as AFTER.1 to AFTER.4 in the facts file. A headless Chromium render of the CAL catalog at about 10:30 UTC listed "IDES EHP8 FOR SAP ERP 6.0 on SAP ASE, June 2021" as Trial and Available on AWS, Azure and Google Cloud, and the catalog's public data returned three IDES EHP8 templates, all available. The template recommends one 8-core, 64 GB Linux machine and shows no license text. SAP's getting started guide for the template lists SAP_APPL 618 and EA-DFPS 618 and says the trial key is "sufficient for exploration purpose". CAL's support page offers support cases only to paying subscribers and sends free-trial users to SAP Community. A listing is not an accepted request: a community report, not re-readable, says new IDES trial requests failed from mid-October 2026.

## What changed in the repository

1. `docs/nco-forge/gcss-army-series/NCO_FORGE_GCSS_CONTENT_CALENDAR_v2_2026-12-02.md`. Section 8 names the system and sets its rules: SAP first, the 30-day window and how to time it across batches, cost including storage after day 30, access through SAP GUI on a computer, and the differences that apply if the S/4HANA 2025 fallback runs. The Playlist 1 paragraph says the batch most likely names every code as published. Section 10 item 7 records the no-attribution-line ruling and two standing rules: never "official, authorized or certified SAP training", and mock screens never traced from an SAP screen or carrying an SAP logo. Section 11 adds rulings 13 to 15. Section 12 replaces the open SAP item with six: post the SAP question, request AWS quota, read the trial agreement without accepting, and three rulings for later cards.
2. `docs/nco-forge/gcss-army-series/SAP_TRAINING_SYSTEM_FACTS_2026-12-07.md`. The research record, generated from the workflow's output, with dashes and banned words in agent prose restructured and quotes left verbatim.
3. `docs/nco-forge/gcss-army-series/SAP_CAL_TRIAL_QUESTION_DRAFT_2026-12-07.md`. The SAP Community question for Tee to post from his own SAP account, with the steps around it.
4. `docs/nco-forge/gcss-army-series/nco-forge-gcss-instructor/SKILL.md`, the repository copy. The mock-screen and naming rule. The synced account copy is Tee's to update.

## Not done here

- The SAP Community question is drafted, not posted. No SAP or AWS account was touched.
- The trial agreement has not been read; it shows only on CAL's acceptance screen after sign-in.
- Whether SAP accepts a new IDES trial request is unknown until one is made.
- The system for the batches after the trial window is unruled.

## DEVON RECEIPT

```text
AREA: NCO
TYPE: SYS_OPS
ARTIFACT: docs/devon/SYS_OPS_nco-forge-sap-training-system-ruling_v1_2026-12-07-1033.md
DATE: 2026-12-07
DECISIONS: Tee ruled on a card for the free 30-day SAP Cloud Appliance Library trial, IDES EHP8 (ECC 6.0) first, over a recommended paid SAP Learning Hub subscription; ask SAP first and accept only after a yes; no SAP trademark line in descriptions.
FINDINGS: No lawful route gives a year on ECC 6; third-party IDES rentals fail the legitimacy test; the CAL catalog listed three IDES EHP8 templates as Trial and Available on 2026-12-07; free-trial users reach SAP only through SAP Community; 221 facts re-checked, 0 refuted.
OPEN: Tee posts the SAP Community question, requests 8 vCPU of AWS quota and reads the trial agreement without accepting; cards later for what counts as SAP's yes, the system after the window, and the registered mark symbol; Playlist 1 most likely names every code as published.
STATUS: Ruling applied in the repository; nothing accepted, bought or posted.
TOKEN: dcp_claude_f18d1fd0d3e6a354456d28bfbbe62973b702de8f
```
