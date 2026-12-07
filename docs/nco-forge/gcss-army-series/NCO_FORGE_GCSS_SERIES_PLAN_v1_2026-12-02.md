# NCO Forge: GCSS-Army in the Supply Room, series plan v1

Prepared 2026-12-02 for Tee. Planning and writing only: nothing rendered, published, spent or changed in any live system.

Built with `nco-forge-gcss-instructor` (`nco-forge-gcss-instructor/SKILL.md` in this folder). Every GCSS-Army fact below traces to `GCSS_ARMY_SUPPLY_FACTS_2026-12-02.md` in this folder, cited by its item number (for example 2.5) or source ID (for example S10), with its grade. **Verify before recording** marks anything to confirm before recording. Since Tee's ruling of 2026-12-07, standard SAP items are checked on an SAP training system, and Army-specific items are named only as published (section 4 has the rule).

Labels used throughout:
- **POLICY**: Army regulation or pamphlet.
- **SYSTEM**: GCSS-Army procedure.
- **SOP**: the unit's local standing operating procedure.
- **ADVICE**: Tee's instructor advice.

---

## 1. Reference study

| Reference | Evidence | Teaching move worth adapting | Where it goes in our series |
|---|---|---|---|
| Sisinty, "This New AI Agent Turns You Into a One-Person Company" (HJN3husu1oM, 16:03, uploaded 2026-05-24) | **Transcript** (pulled 2026-12-02) and **listing**. No playback: the September watch job was refused for credits, and I did not watch it now. I make no claim about its editing. | Before the demo he names both tests and the result each must deliver: "Test one ... a strategy to make this the number one coffee brand ... In test two ... a live storefront at the end. If it can do that, it can literally change how someone starts a company." Our version: Tee names Case A and Case B in the first minute with what "done" looks like for each. Example: "First, a request that's still open. Then one the system says arrived, but the section says didn't." | Every episode's opening, by 0:45. The template field "state both cases up front." |
| Sisinty, "Forget Prompt Engineering" (KjNsnE_vsyc, 16:32, uploaded 2026-05-02) | **Listing**: description chapters put "Workflow 1" at 9:14 and "Workflow 2" at 10:32. **Transcript** for the words. **Prior documented visual observation** (2026-09-15 spec, watch job job_46a21966): a seven-step workflow diagram 9:44 to 10:16 and a results card at 11:51. | He moves from concept to application with "stop thinking in tools and start thinking in problems," works two problems as before, steps, result, then hands off: "You see what just happened across those problem statements? I did not teach you a tool. I taught you a workflow." Tee's handoff in GCSS terms: "Notice I never told you to memorize a screen. I showed you the order of the check: request, flow, receipt, issue. That order works on any line." His second workflow is a different problem; ours changes one fact in the same problem, so the viewer re-uses the skill instead of watching a new one. | The debrief of every episode, and the Episode 1 debrief line exactly. |
| Cisco Coppage LLC, "GCSS Army Order History Tutorial" (SsKc6wCTvbE, 3:08, uploaded 2018-01-25) | **Transcript** and **listing**, pulled by this session on 2026-12-02 through Firecrawl's YouTube reader. That pull is not in the facts file. No playback. The same VL06I path appears in Coppage's later tutorial, facts S14. | One narrow task, framed by why before how: "the history of supplies ordered ... can be beneficial if you need the NIN or material number to create a new operational or basic load list." Then the path: Unit Supply menu, Reservations Management, VL06I, "list of inbound deliveries," search by Provisional storage location, clear the delivery date, execute, switch to item view for the material number. Two cautions for us. First, VL06I lists deliveries the SSA has already issued (18-series), so it cannot show a request that has not shipped (facts 2.11, 2.12). Second, the tutorial is from 2018 and independent. | Pilot shape: one narrow task, the reason stated before the first click. The material-number use becomes Episode 4. The VL06I limit is the lesson of Episode 3. |
| GCSS-Army Common Core, "Functional Flow": "Item is on hand @ SSA" and "Item is not on hand @ SSA" | **Listing**: titles confirmed from the page text through a search index (facts 1.1, S1). No playback; run times and screen sequence are **Verify before recording** (1.2, 1.3). The related public lesson gives the split at the "On Hand?" check (1.5, 1.6). | The Army pairs two lessons that are identical until one condition changes: whether the SSA has the item. That single change produces a different document chain (outbound delivery from stock, or a 45-series purchase order to National). That is the Case A / Case B rule exactly: same request, one fact changed, different evidence and a different decision. | Episode 2 is built directly on this pair. The rule "Case B changes exactly one fact" in the skill. |

---

## 2. Playlist architecture

### Master playlist

**Title:** GCSS-Army for Unit Supply: Work the Problem, Not the Screen

**Description:**
> Twelve working lessons for 92Y Soldiers and unit supply NCOs. Each one starts with a real supply-room problem, works it on fictional training records, then changes one fact so you can see how the decision changes. Watch in order, or jump to the problem in front of you.
>
> Presented with a synthetic voice and synthetic likeness of Terrance Veal, used with his consent.
>
> NCO Forge is independent and not affiliated with or endorsed by the U.S. Army, DoD or the GCSS-Army program office.
>
> All records shown are fictional training data. Screens are training illustrations, not GCSS-Army screens. Check every procedure against your current End User Manual Plus and your unit SOP.

**Audience:** 92Y Soldiers from AIT through their first unit supply room, supply sergeants training new clerks, and NCOs who inherited a supply room.

**Completion outcome:** The viewer can trace any request from submission to the section that received it, decide what they can fix at the clerk level and what to elevate, and give a status update that names its evidence and its unknowns.

*Disclosure placement note: the synthetic line must sit in the first three lines of each video description. On a playlist description the order above puts it second; Tee's ruling decides whether playlists follow the same rule.*

### Playlist 1: Find It in GCSS-Army

**Public title:** Find It in GCSS-Army: Requests, Deliveries and Document Numbers

**Description:**
> Before you reorder, call the SSA, or tell a section "it's coming," find the record. These four lessons show you where a request lives in GCSS-Army, what its document numbers tell you, and how to pull the right item from history.

**Audience:** New clerks and anyone who answers "where's my stuff?"

**Completion outcome:** Given a section's complaint, the viewer finds the matching request, reads its stage from the record, and says what it shows and what it does not.

### Playlist 2: Work the Discrepancy

**Public title:** Work the Discrepancy: When the Count, the Record and the Section Disagree

**Description:**
> The system says one thing, the shelf says another, the section says a third. These four lessons show you how to investigate a mismatch, what a clerk can resolve, and when to take it to your supply sergeant.

**Audience:** Clerks with a few weeks at the terminal; supply sergeants teaching judgment calls.

**Completion outcome:** Given a mismatch, the viewer names which record proves what, resolves what sits at the clerk level, and writes the elevation in one paragraph.

### Playlist 3: Run the Supply Room

**Public title:** Run the Supply Room: Weekly Reviews, Defensible Updates and a Capstone

**Description:**
> Running a supply room is a routine, not a rescue. Review the open orders every week, reconcile what arrived, brief the boss with evidence, then work a full Monday morning using everything from the first two playlists.

**Audience:** Supply sergeants, NCOs newly responsible for a supply room, and clerks ready for more.

**Completion outcome:** The viewer runs a weekly exception review and delivers a status update that survives the question "how do you know?"

---

## 3. Twelve-week calendar

| Week | Playlist | Searchable title | Target role | Next watch |
|---|---|---|---|---|
| 1 | Find It | Before You Reorder: How to Check Order History in GCSS-Army | 92Y clerk | Ep 2 |
| 2 | Find It | GCSS-Army Document Numbers: What 71, 18 and 45 Tell You | 92Y clerk | Ep 3 |
| 3 | Find It | What's Ready at the SSA: Reading VL06I in GCSS-Army | 92Y clerk | Ep 4 |
| 4 | Find It | Order the Right Item: Find the Material Number in GCSS-Army History | 92Y clerk | Ep 5 |
| 5 | Discrepancy | Short at Pickup: Full or Partial Goods Receipt in GCSS-Army | 92Y clerk | Ep 6 |
| 6 | Discrepancy | Received but Never Delivered: Prove What Went to the Section | Clerk, supply sergeant | Ep 7 |
| 7 | Discrepancy | GCSS-Army Supply Status Codes: When to Wait, When to Elevate | Clerk, supply sergeant | Ep 8 |
| 8 | Discrepancy | Cancel It or Receive It? Stopping a Request You No Longer Need | Supply sergeant | Ep 9 |
| 9 | Run the Room | The Weekly Open-Order Review in GCSS-Army | Supply sergeant | Ep 10 |
| 10 | Run the Room | Shipped, Paid, Never Received: Goods Receipt Reconciliation | Supply sergeant | Ep 11 |
| 11 | Run the Room | Brief the Boss: A Supply Status Update You Can Defend | Supply sergeant, NCOIC | Ep 12 |
| 12 | Run the Room | Capstone: Monday Morning in the Supply Room | All | Ep 13 (Season 2, in the calendar v2) |

All episodes are 16:9, presenter led, 10 to 15 minutes measured from the rendered file.

Dated schedule: this table is superseded by section 4 of `NCO_FORGE_GCSS_CONTENT_CALENDAR_v2_2026-12-02.md`, which dates these twelve episodes from Tuesday 2027-01-12 (ruled 2026-12-07).

---

## 4. Teaching briefs

Fictional constants used across the series (all **TRAINING DATA, FICTIONAL**):
- Unit: Training Company, "TRN Co."
- Supply room storage location: TRN1
- DODAAC in document numbers: W0TRN0, an invalid training value
- Clerks: SPC Training-A and PFC Training-B
- Supply sergeant: SSG Training-C

Document-number prefixes follow the published ASC table (facts 2.8, S10, Verified 2019).

Ruled 2026-12-07: Tee no longer holds GCSS-Army access, and live checks run on an SAP training system only. Every Z or Y code in these briefs (ZPROSTAT, ZEDF, ZMB59 and the rest) cannot be checked live. Name it as published, with its source, and never show it on a mock screen as today's layout. Read every "Verify before recording" line below that way: standard SAP items are checked on the training system, and Army-specific items are said on camera as published, not as confirmed. `NCO_FORGE_GCSS_CONTENT_CALENDAR_v2_2026-12-02.md` section 8 has the full rule.

### Episode 1. Before You Reorder: How to Check Order History in GCSS-Army

- **Week / playlist:** 1, Find It
- **Target role:** 92Y clerk
- **Objective:** Given a section's "it never came" report, the viewer finds the request in GCSS-Army and states whether it is open, shipped or received, before ordering again.
- **Opening line:** "The section says the toner never showed up. Before you order it again, show me what happened to the first request."
- **Case A:** Request W0TRN063060041 for four toner cartridges is open with status BB.
  - Check: the order status report for TRN1.
  - Find: status BB, backordered, and no 18-series delivery in the document flow.
  - Decide: do not reorder.
  - Confirm: the document flow shows the request stops at the 71-series order.
  - Pause: after the status report, "Before you decide, what do you check next?" Answer: the document flow, to see whether an 18 exists.
- **Case B (one fact changed):** The record shows four received, but the section says it got two. The pause asks what the viewer checks after the receipt. Reveal: the system shows four received and four issued to the section, but the signed local issue log covers two. A system receipt proves the supply room received the toner. It does not prove the section got it.
- **Evidence to read:** status code, ordered quantity, received quantity, document flow chain, material document lines, issue log signature.
- **Frames:** Tee on camera for the open, the change and the debrief. Full frame for every record. No PIP while quantities are compared.
- **Common error:** Treating "received" in the system as "the section has it."
- **Exercise:** A line shows status BB and an estimated ship date. The section asks if they should buy it locally. What do you say? **Answer key:** Tell them what the record shows: open, backordered, estimated ship date. Say the decision to buy another way belongs to the supply sergeant, and take it there. Do not reorder in the system.
- **Next watch:** Ep 2. "You just saw 71 and 18 on that record. Next week, what every prefix tells you before you open a single screen."
- **Sources:**
  - SYSTEM: ZPROSTAT (2.1, Verified 2016 to 2017; still current 2.4, Likely); ZEDF (2.5, Verified); status codes (2.19, Verified 2017); goods receipt effect (2.22, Verified); material document list (2.28, Likely); Goods Recipient on the reservation (2.32, Likely).
  - POLICY: AR 710-4 para 1-8, system-generated hand receipts permitted (2.34, Verified 15 Apr 2026).
  - SOP: the paper issue log.
  - ADVICE: "find the first request before you reorder."
- **Verify before recording:** ZPROSTAT and ZEDF are named as published, not checked live (ruled 2026-12-07); MB51 labels for user and time on the SAP training system, with ZMB59 named as published; GCSS-Army times stay "reported in GMT" (2.28 to 2.30, Likely); whether your unit orders toner through GCSS-Army or the government purchase card (if GPC, the record lives outside GCSS-Army and Case A needs a different item).

The full recordable script for Episode 1 is in section 5.

### Episode 2. GCSS-Army Document Numbers: What 71, 18 and 45 Tell You

- **Week / playlist:** 2, Find It
- **Target role:** 92Y clerk
- **Objective:** Given a request's document flow, the viewer names the stage from the prefixes (10, 71, 18, 45) and says whether the SSA had the item on hand.
- **Opening line:** "Every number on that screen is telling you where your request is. Most clerks read past them. Let's read them."
- **Case A (item on hand at the SSA):** Flow for a box of batteries shows 10-series purchase requirement, then 71-series unit request, then 18-series inbound delivery.
  - Check: ZEDF on the DoD document number.
  - Find: an 18 appears.
  - Decide: it is ready or near ready for pickup.
  - Confirm: open VL06I and find the same 18.
- **Case B:** Same request, but the SSA did not have it. The flow shows a 45-series purchase order to National tied to the 71, and no 18 yet. Pause: "Where is it, and when do you tell the section to expect it?" Reveal: the 45 means the SSA ordered from National, so there is a longer wait and no pickup yet. Update the section with "ordered from National by the SSA; no ship confirmation yet."
- **Evidence to read:** the prefix of each document in the flow, and which documents link to the 71.
- **Frames:** Tee on camera for the open and the debrief. Full frame for both document flows side by side, held while each prefix is read.
- **Common error:** Telling the section "it's at the SSA" when no 18 exists.
- **Exercise:** A flow shows 10 and 71, nothing else. What stage is it at? **Answer key:** Requested and passed as a unit order. Not issued, not shipped. No pickup yet.
- **Next watch:** Ep 3. "When an 18 shows up, this is the screen that tells you it's waiting for you."
- **Sources:**
  - SYSTEM: prefixes (2.8, Verified 2019, S10); on-hand and not-on-hand split (1.5, 1.6); 45-series to National (1.6, Likely); ZEDF (2.5).
  - The Common Core pair (1.1, titles Verified).
- **Verify before recording:** watch both Common Core videos and confirm the split matches; confirm ZEDF output layout, and specifically whether a unit's ZEDF shows the SSA's 45-series order to National (1.6 is Likely and describes the SSA-level lesson); do not script 49 and 50 material-document prefixes, because the sources disagree (2.9).

### Episode 3. What's Ready at the SSA: Reading VL06I in GCSS-Army

- **Week / playlist:** 3, Find It
- **Target role:** 92Y clerk
- **Objective:** The viewer opens the Inbound Delivery Monitor for their storage location, finds what is waiting at the SSA, and says what a missing line can and cannot mean.
- **Opening line:** "Before you drive to the SSA, know what's waiting for you there. One screen tells you."
- **Case A:** Cleaning supplies, delivery 1800077355, quantity 6.
  - Check: VL06I, "For Goods Receipt," storage location TRN1.
  - Find: the line, with its created-on date of yesterday.
  - Decide: pick it up today.
  - Confirm: the delivery number on the list matches the 18 in the request's document flow.
- **Case B:** The section asks about its toner, and the toner is not on the VL06I list. Pause: "Is it lost? What do you check next?" Reveal: a missing line means one of two things. Either the SSA has not issued it yet (no 18-series), or it was already received, which closes the inbound delivery. Open ZEDF on the document number. An 18 with a receipt means it arrived, so go to Episode 6. No 18 means not shipped, so go back to Episode 1.
- **Evidence to read:** VL06I delivery number, created date and quantity; then the ZEDF flow.
- **Frames:** Tee on camera for the open and the Case B judgment. Full frame for the list and the flow.
- **Common error:** Calling the SSA "lost" for a request that never reached the list, or that was already received.
- **Exercise:** VL06I shows a line created 21 days ago, never received. What do you do? **Answer key:** Tell your supply sergeant today, then pick it up and post the receipt the way they direct (ADVICE; SOP governs). Episode 10 covers why it matters.
- **Next watch:** Ep 4. "You know what's coming. Next, make sure what you order next time is the right item."
- **Sources:**
  - SYSTEM: VL06I purpose (2.11, Verified); path (2.14, 2.15, Likely); still taught in 2025 and 2026 (2.16, Likely); posting the receipt closes the inbound delivery (2.22, Verified).
  - Inference: "missing means not issued or already received" is reasoned from 2.12 and 2.22, not stated by a source.
- **Verify before recording:** the menu path in your build and any My Workplace tile (2.17); VL06I column labels (2.21); that a received delivery drops off the "For Goods Receipt" list.

### Episode 4. Order the Right Item: Find the Material Number in GCSS-Army History

- **Week / playlist:** 4, Find It
- **Target role:** 92Y clerk
- **Objective:** The viewer pulls the material number of a previously received item from history and confirms it matches what the section needs before requesting it.
- **Opening line:** "The section wants 'the same toner as last time.' Last time is in the system. Let's go get it."
- **Case A:** S6 asks for "the same toner as last time" for its printer, model TRN-P100 (fictional).
  - Check: inbound delivery history for TRN1 with the delivery date cleared, switched to item view.
  - Find: one toner line, material TRN-TONER-0004 (invalid training number), description "TONER, BLACK, TRN-P100."
  - Decide: request TRN-TONER-0004.
  - Confirm: the printer model in the description matches the model the section gave you.
- **Case B:** History shows two toner lines: TRN-TONER-0004 for TRN-P100 and TRN-TONER-0009 for TRN-P200. Pause: "Which one do you order? What do you check first?" Reveal: neither yet. Ask the section which printer, then match it to the description. The wrong number fits the wrong printer.
- **Evidence to read:** material number and description columns, two lines kept in view together.
- **Frames:** Full frame for history. Tee on camera for the "ask the section" call.
- **Common error:** Ordering from the description alone.
- **Exercise:** One line's unit of issue is "each," the other's "box of 2." The section wants four cartridges. What quantity goes on each? **Answer key:** Four if ordering "each," two if ordering "box of 2." Confirm the unit of issue before entering a quantity.
- **Next watch:** Ep 5. "You ordered the right item. When it shows up, here's how to receive it right, even when the count is short."
- **Sources:**
  - SYSTEM: the history path and item view come from the Coppage order history tutorial (SsKc6wCTvbE, transcript pulled 2026-12-02; independent, 2018, Likely). Stock overview MMBE is named in the Army G-4 pocket guide (2.6, S5, 2017, Likely for its use).
  - No official source names the history path for this purpose.
- **Verify before recording:** the item view and its column labels; how the unit of issue displays; whether MMBE or another view is the better official path in your build.

### Episode 5. Short at Pickup: Full or Partial Goods Receipt in GCSS-Army

- **Week / playlist:** 5, Discrepancy
- **Target role:** 92Y clerk
- **Objective:** At pickup, the viewer counts against the inbound delivery and posts a full or partial goods receipt that matches what is physically in hand.
- **Opening line:** "Count it before you post it. The system will believe whatever number you give it."
- **Case A:** Cleaning supplies, delivery 1800077355, quantity 6, picked up at the SSA.
  - Check: count the cart against the delivery line in VL06I.
  - Find: six on the cart, six on the line.
  - Decide: post the full goods receipt.
  - Confirm: the line leaves the "For Goods Receipt" list.
- **Case B:** Five on the cart. Pause: "Do you post six and sort it out later? What do you do first?" Reveal: post a partial receipt for five so the record matches what you hold, and tell the SSA before you leave (ADVICE; the SSA's procedure and your SOP govern the shortage report).
- **Evidence to read:** delivery quantity against the counted quantity.
- **Frames:** Full frame for the delivery line. Tee on camera at the cart beat (illustrated) and in the debrief.
- **Common error:** Posting the full quantity to save time.
- **Exercise:** You posted six and later find five. Who do you tell first? **Answer key:** Your supply sergeant, today. Treat correcting a posted receipt as their call (ADVICE; verify your unit's procedure).
- **Next watch:** Ep 6. "Now prove the five you received actually reached the section."
- **Sources:**
  - SYSTEM: goods receipt effect (2.22, Verified); button path (2.23, Likely); partial receipt (2.20, Likely).
  - POLICY: AR 710-2 para 5-3, goods receipt reconciliation (2.27, Verified).
- **Verify before recording:** the partial receipt option and its labels in your build; the SSA shortage procedure at pickup; who may reverse a posted receipt.

### Episode 6. Received but Never Delivered: Prove What Went to the Section

- **Week / playlist:** 6, Discrepancy
- **Target role:** Clerk, supply sergeant
- **Objective:** The viewer uses the reservation, the goods issue record and the signed issue record to show what was issued to a section, and separates the system's record from evidence of delivery.
- **Opening line:** "The system says you issued it. The section says they never got it. Which one is right? Maybe neither."
- **Case A:** Batteries, quantity 2, for S6.
  - Check: the reservation, the material document list for TRN1, and the issue log.
  - Find: the reservation names Goods Recipient "S6 SECTION," quantity 2. The material document list shows a goods issue of 2. The log shows S6 signed for 2.
  - Decide: closed. Tell S6 what the records show.
  - Confirm: all three records agree on quantity and section.
- **Case B:** Goods receipt of 2 posted, but no goods issue against the reservation. Pause: "Where are they? What do you check next?" Reveal: by the system, still in the supply room. Check stock on hand, then count the shelf.
- **Evidence to read:** Goods Recipient field, goods issue line, stock on hand, issue log.
- **Frames:** Full frame for all records, ideally three panels side by side. Tee on camera for the open and the "maybe neither" judgment.
- **Common error:** Posting an issue without a signature, or taking a signature without posting the issue.
- **Exercise:** The log shows a signature, and the system shows no issue. Which record is wrong? **Answer key:** The system record: the items left without the issue being posted. Take it to your supply sergeant to correct under unit guidance (ADVICE).
- **Next watch:** Ep 7. "Some requests never arrive at all. The status code tells you whether to wait."
- **Sources:**
  - SYSTEM: MB21 reservation with Goods Recipient, and goods issue (2.32, Likely, 2016); material document list (2.28, Likely).
  - POLICY: AR 710-4 para 1-8 (2.34, Verified 15 Apr 2026).
  - SOP: the issue log.
- **Verify before recording:** whether Goods Recipient carries through to the goods issue (facts checklist 7); the movement type your unit uses; whether your SOP requires a signed paper record.

### Episode 7. GCSS-Army Supply Status Codes: When to Wait, When to Elevate

- **Week / playlist:** 7, Discrepancy
- **Target role:** Clerk, supply sergeant
- **Objective:** The viewer reads the supply status code on an open request and chooses to wait, act or elevate.
- **Opening line:** "Two letters on that line decide your next move. Read them before you pick up the phone."
- **Case A:** Request W0TRN063200057, paper, ordered 10, received 0.
  - Check: ZPROSTAT for TRN1.
  - Find: status BB, estimated ship date 2026-12-20.
  - Decide: wait, and update the section with the date.
  - Confirm: a re-check is set for the weekly review.
- **Case B:** Same request, now status CA. Pause: "Wait or act? What do you check?" Reveal: CA means rejected, so the request is no longer moving. Take it to the supply sergeant with the reason, so it can be corrected and resubmitted (ADVICE on who acts; verify your SOP).
- **Evidence to read:** status code column, estimated ship date.
- **Frames:** Full frame for the code, with a training card listing the codes discussed. Tee on camera for the decision.
- **Common error:** Telling a section "it's on order" when the request was rejected.
- **Exercise:** What do BQ and DG mean for your status update? **Answer key:** BQ: cancelled at the requisitioner's request. DG: shipment confirmed. Verify both against your current code table.
- **Next watch:** Ep 8. "Sometimes the right answer is to stop the request yourself."
- **Sources:** status codes BA, BB, BK, BQ, CA, DG (2.19, Verified 2017, S5, S3); ZPROSTAT shows SSA status and estimated ship date (2.18, Likely).
- **Verify before recording:** the current code table; where the code and date display in ZPROSTAT; how a rejection reason appears.

### Episode 8. Cancel It or Receive It? Stopping a Request You No Longer Need

- **Week / playlist:** 8, Discrepancy
- **Target role:** Supply sergeant
- **Objective:** The viewer decides from the document flow whether a request can still be stopped at the unit, and who has to do it.
- **Opening line:** "The section doesn't need it anymore. Before you try to cancel, find out how far it's already gone."
- **Case A:** S6 no longer needs a request for 3 binders, reservation RES-TRN-0042.
  - Check: the reservation list (MB25, 2.6, Likely), then ZEDF on the document number.
  - Find: the reservation exists, with no 10, 71 or 18 after it.
  - Decide: change or delete the reservation quantity, after your supply sergeant approves (ADVICE; who may do it is a role question, see Verify).
  - Confirm: the reservation shows the new quantity.
- **Case B:** Same request, but an 18-series delivery already exists. Pause: "Can you still cancel? What do you check?" Reveal: it has shipped, so this is past the unit's cancel point. Receive it and take the excess to your supply sergeant. Don't refuse it at the counter on your own (ADVICE).
- **Evidence to read:** the stage in the document flow.
- **Frames:** Full frame for the flow. Tee on camera for the authority call.
- **Common error:** A clerk cancelling something they lack the permission or authority to cancel.
- **Exercise:** A 71 exists with no 18. Who can request cancellation? **Answer key:** That depends on your unit's role set, so ask your supply sergeant. Order-level cancellation goes through the SSA (ME22N, SSA side).
- **Next watch:** Ep 9. "Catch these before they ship, with a weekly review."
- **Sources:**
  - SYSTEM: MB22 (3.6, Likely); ME22N cancellation request to National (3.6, Verified, SSA level); a reservation zeroed shows as cancelled on IWBK (3.6, Likely).
- **Verify before recording:** whether MB25 or ZEDF shows a reservation that has gone no further; which unit role may change, delete or cancel (3.5 to 3.7); the current cancellation path at unit level; what happens to excess received after shipment (SOP). This episode needs the most verification in the series.

### Episode 9. The Weekly Open-Order Review in GCSS-Army

- **Week / playlist:** 9, Run the Room
- **Target role:** Supply sergeant
- **Objective:** The viewer runs an order status report for the storage location and a date range, and flags the lines that need action this week.
- **Opening line:** "Thirty minutes once a week, or a surprise every day. Your choice."
- **Case A:** ZPROSTAT for TRN1, last 90 days.
  - Check: run the report and sort by status.
  - Find: eight open lines, two BB with ship dates and one with an 18 never received.
  - Decide: pick up the 18 this week, and note the BB dates.
  - Confirm: re-run the report after pickup; the 18 line shows received.
- **Case B:** Two open lines for material TRN-TONER-0004, ordered 9 days apart by the same section. Pause: "Mistake or real need? What do you check?" Reveal: ask the requester. If it's a duplicate, stop the later one (Episode 8).
- **Evidence to read:** report rows, material numbers, dates.
- **Frames:** Full frame for the report, held through the sort. Tee on camera for the duplicate judgment.
- **Common error:** Reviewing only the lines someone complains about.
- **Exercise:** Write the review cadence for your room. **Answer key:** Weekly, on the same day, with the same report (ADVICE). Your SOP rules.
- **Next watch:** Ep 10. "Some lines look done and aren't. Here's the one the regulation cares about."
- **Sources:**
  - SYSTEM: ZPROSTAT search by plant, storage location, date range and material (2.1, Verified).
  - ADVICE: weekly cadence.
- **Verify before recording:** the selection screen fields; whether ZPROSTAT layouts can be saved in your build (no source covers this).

### Episode 10. Shipped, Paid, Never Received: Goods Receipt Reconciliation

- **Week / playlist:** 10, Run the Room
- **Target role:** Supply sergeant
- **Objective:** The viewer finds deliveries that were issued to the unit but never posted as received, and acts on each.
- **Opening line:** "If the SSA shipped it and you never posted it, the Army paid for something your books say you don't have."
- **Case A:** VL06I for TRN1.
  - Check: "For Goods Receipt" list, sorted by created date.
  - Find: delivery 1800077402, cleaning supplies, quantity 4, created 21 days ago.
  - Decide: tell the supply sergeant, then pick it up and post it.
  - Confirm: the line leaves the list, and ZPROSTAT shows it received.
- **Case B:** Same delivery, but the item is already on your shelf: someone picked it up and never posted it. Pause: "Do you post it now? What do you check first?" Reveal: check the shelf count against the delivery, then take it to your supply sergeant before posting. A late receipt may need a correct date and an explanation (ADVICE; verify your procedure).
- **Evidence to read:** delivery created date, shelf count.
- **Frames:** Full frame for the list. Tee on camera for the "before you post" call.
- **Common error:** Quietly posting late receipts without telling anyone.
- **Exercise:** Name one reason a delivery sits unreceived. **Answer key:** Not picked up; picked up and not posted; or issued to the wrong storage location. That last one needs your supply sergeant and the SSA. VL33N is named for deleting a mis-issued delivery (2.26, Needs CAC).
- **Next watch:** Ep 11. "Now turn what you found into a status update."
- **Sources:**
  - POLICY: AR 710-2 para 5-3 (2.27, Verified; 1 Jul 2024 with Change 001).
  - SYSTEM: VL06I (2.11, Verified).
- **Verify before recording:** how your build sets a late receipt's posting date; whether VL33N applies at unit level; who handles a mis-issued delivery.

### Episode 11. Brief the Boss: A Supply Status Update You Can Defend

- **Week / playlist:** 11, Run the Room
- **Target role:** Supply sergeant, NCOIC
- **Objective:** The viewer delivers a status update that states each fact, the record it came from, what is unknown and who acts next.
- **Opening line:** "The first question after your update will be 'how do you know?' Answer it before they ask."
- **Case A:** The first sergeant asks about S6's printer paper request, W0TRN063280071.
  - Check: ZPROSTAT and ZEDF.
  - Find: ordered 10, received 10, 18-series 1800077418, issued to S6 with a signature in the log.
  - Decide: brief it closed.
  - Confirm: say which record proves each line.
- **Case B:** Same request, but this week's shelf count is 6. Pause: "Which number do you brief? What do you check?" Reveal: brief both, and name the conflict. Don't pick a winner without evidence. Check for an unposted issue, then the log.
- **Evidence to read:** the four-line briefing card beside the records.
- **Frames:** Tee on camera for most of this one; it is a judgment episode. Full frame for the card and the two conflicting records.
- **Common error:** Briefing the system's number as fact.
- **Exercise:** Rewrite "the toner is lost" as a defensible update. **Answer key:** "System shows four received on 4 Jan and four issued to S6 the same day. S6's signature covers two. Two are unaccounted for. I'm checking with the clerk who posted it and will report by 1600 tomorrow."
- **Next watch:** Ep 12. "Put the whole series to work in one Monday morning."
- **Sources:**
  - ADVICE: the briefing format.
  - SYSTEM: the records it reads, ZPROSTAT (2.1) and ZEDF (2.5), both Verified.
- **Verify before recording:** whether your unit has a mandated status format (SOP).

### Episode 12. Capstone: Monday Morning in the Supply Room

- **Week / playlist:** 12, Run the Room
- **Target role:** All
- **Objective:** The viewer works three section complaints in one session using order history, document numbers, receipt checks and the status update, and orders them by urgency.
- **Opening line:** "Three sections, three complaints, one hour before the commander's meeting. Let's work it."
- **Case A:** Toner for S6 (W0TRN063060041), batteries for S1 (W0TRN063250063), and cleaning supplies for S4 (delivery 1800077402).
  - Check: ZPROSTAT and ZEDF for each, then VL06I, then the log.
  - Find: the toner is open with BB; the batteries have an 18 waiting at the SSA; the cleaning supplies are received, issued and signed for.
  - Decide: tell S6 the date, pick up the batteries, and close out S4.
  - Confirm: each update names its record.
- **Case B:** Ten minutes before the meeting, the toner line changes to CA. Pause: "What changes in your brief? What do you check?" Reveal: the toner moves from "waiting" to "needs action." Read the rejection, then elevate it with the reason.
- **Evidence to read:** each record from the earlier episodes.
- **Frames:** Alternating. Full frame for each record; Tee on camera for the triage and the brief.
- **Common error:** Working complaints in the order they were shouted.
- **Exercise:** Order the three by urgency and say why. **Answer key:** Toner first (needs action), then batteries (pick up today), then cleaning supplies (closed; tell S4).
- **Next watch:** Ep 13. "Season 1 is done. Next week, moving property between platoons: sub-hand receipt or lateral transfer."
- **Sources:** ZPROSTAT (2.1), ZEDF (2.5), VL06I (2.11), status codes (2.19), goods receipt (2.22), with the grades given in those episodes.
- **Verify before recording:** every Verify item from Episodes 1, 3, 6, 7 and 11.

---

## 5. Episode 1, recordable

**Title:** Before You Reorder: How to Check Order History in GCSS-Army
**Target runtime:** about 12:40, to be measured from the rendered file.

### Fictional training records (label every one on screen: TRAINING DATA, FICTIONAL)

**Record 1. Order status report (training illustration), Case A**

| Field (labels to verify) | Value |
|---|---|
| Storage location | TRN1 |
| DoD document number | W0TRN063060041 |
| Material | TRN-TONER-0004 (invalid training number), TONER, BLACK, TRN-P100 |
| Ordered quantity | 4 |
| Received quantity | 0 |
| Order | 7100004521 |
| Status | BB |
| Estimated ship date | 2027-01-21 |

**Record 2. Document flow (training illustration), Case A**

Purchase requirement 1000088812, then unit request 7100004521. No 18-series inbound delivery.

**Record 3. Order status report, Case B**

Same request, ordered 4, received 4, status closed.

**Record 4. Document flow, Case B**

1000088812, then 7100004521, then inbound delivery 1800077310. The receipt itself is read from Record 3 and Record 5, not from the flow.

**Record 5. Material document list (training illustration), Case B.** On-screen caption: "Column labels and time zone pending verification." The Goods recipient, Posted by and time columns are Needs CAC (facts 2.30 and checklist item 7). Under the 2026-12-07 ruling they are checked as standard MB51 behavior on the SAP training system; GCSS-Army's own labels stay unconfirmed, which the caption says. If the training system does not show them, the script drops them.

| Movement | Quantity | Goods recipient | Posted by | Date / time |
|---|---|---|---|---|
| Goods receipt | 4 | (none) | SPC Training-A | 2027-01-04 14:22 |
| Goods issue | 4 | S6 SECTION | SPC Training-A | 2027-01-04 15:05 |

**Record 6. Stock on hand, TRN1, material TRN-TONER-0004:** 0

**Record 7. Supply room issue log (SOP, paper)**

| Date | Item | Qty | Section | Signature |
|---|---|---|---|---|
| 4 Jan | Toner cartridge | 2 | S6 | SGT Training-D |
| (blank line, no second entry) | | | | |

### Rundown

| Time | What Tee says | What the viewer sees |
|---|---|---|
| 0:00 to 0:12 | "The section says the toner never showed up. Before you order it again, show me what happened to the first request." | Tee on camera, medium shot at the desk. |
| 0:12 to 0:40 | "By the end of this, you'll find any request in GCSS-Army and say whether it's open, shipped or received, and what that does not prove. We'll work two cases. First, a request that's still open. Then one the system says arrived, and the section says didn't." | Tee on camera. Lower third: "Objective: open, shipped or received, and what it doesn't prove." |
| 0:40 to 0:58 | "I'm Tee. Retired Sergeant First Class, former 92Y. I trained Soldiers on GCSS-Army during its fielding. Everything you'll see today is training data. None of it is real." | Tee on camera. Disclosure card: "Presented with a synthetic voice and synthetic likeness of Terrance Veal, used with his consent." Then "TRAINING DATA, FICTIONAL. Training illustrations, not GCSS-Army screens." |
| 0:58 to 1:35 | "Here's why this matters. If you reorder something that's already on its way, now you've got two requests, and only one need. Somebody's going to spend time untangling it, and it might be you. Two minutes in the record saves that." | Tee on camera. |
| 1:35 to 2:20 | "Start with the order status report. Army training material publishes it as ZPROSTAT; check the name on your system. Search by your storage location and a date range wide enough to catch the request. If you know the material number, use it." | Full frame. Text card, no selection screen: "Order Status Report, published as ZPROSTAT (GCSS-Army training lesson; Army G-4 pocket guide, 2017). Search by storage location, date range, material." |
| 2:20 to 3:05 | "There's our toner. Read across with me. Document number, ending 0041. Ordered quantity, four. Received, zero. Status, B-B. That's backordered. And an estimated ship date of the twenty-first." | Full frame, Record 1. Pointer moves field by field. Each field holds at least three seconds. |
| 3:05 to 3:25 | "Backordered. Before you tell the section anything, and before you reorder, what do you check next? Pause it." | Tee on camera. On screen: "What do you check next?" Five-second hold. |
| 3:25 to 4:20 | "Now the document flow. The GCSS-Army training lesson publishes it as ZEDF; check the name on your system. Look up that document number. You see a 10, the purchase requirement. Then a 71, the unit's request. What you don't see is an 18. When an 18 shows up, the SSA has issued it. No 18, no shipment." | Full frame, Record 2. Each document boxed as read. Empty slot labeled "18-series: not present." |
| 4:20 to 4:35 | "Status and flow agree. The request is alive, and it hasn't shipped. So do you reorder?" | Tee on camera. |
| 4:35 to 5:30 | "Don't reorder. The first request is alive. It's backordered, with a date. Here's what you tell the section. 'Your toner request is still open. It's backordered at the supply level, with an estimated ship date of 21 January. Nothing has shipped yet. I'll check it again at Thursday's review and tell you if the date moves. What I don't know is whether that date holds.'" | Tee on camera. Status update card, full frame, with the line "Unknown: whether the date holds." |
| 5:30 to 6:05 | "Now change one fact. Same request. But this time, the record says all four arrived, and the section says they got two." | Tee on camera. |
| 6:05 to 7:05 | "Order status report. Ordered four, received four, closed. Document flow: 10, 71, and now an 18, inbound delivery ending 7310. The SSA issued it, and the status report says our supply room received four." | Full frame, Records 3 and 4. Quantities "4" and "4" boxed together. |
| 7:05 to 7:25 | "So the system says four. The section says two. Stop here. What do you check next? Pause it." | Tee on camera. On screen: "What do you check after the receipt?" Five-second hold. |
| 7:25 to 8:45 | "Here's what I'd check. What happened after the receipt. Pull the material document list for that material in our storage location. First line, goods receipt, four, posted at 14:22. GCSS-Army times are reported in GMT, so convert it. Second line, goods issue, four, Goods Recipient S6 Section, at 15:05. Stock on hand now: zero. So the system says all four went to S6." | Full frame, Record 5, then Record 6. Each line boxed in turn. Caption: "GCSS-Army times are reported in GMT." |
| 8:45 to 9:40 | "Now the evidence the section actually got them. Our issue log. S6 signed for two on the fourth. No second line. That's the gap. The goods receipt proves the supply room received four. The goods issue says we gave S6 four. The signature proves they took two." | Full frame, Record 7, then a three-row comparison card: "Received: 4 (system). Issued: 4 (system). Signed for: 2 (log)." |
| 9:40 to 10:35 | "This is the judgment call. A system receipt is our record. It is not proof the section has it. Don't reorder, and don't fix the record yourself. Take it to your supply sergeant today. Here's the update to the section. 'The system shows four received on 4 January and four issued to S6 the same day. Your signature on our log covers two. I don't know yet where the other two are. I'm not reordering. I'm checking with the clerk who posted the issue, and the supply sergeant has it. I'll get back to you by 1600 tomorrow. Please check your area too.'" | Tee on camera, then the status update card, full frame, with "Unknown: location of 2 cartridges." |
| 10:35 to 11:40 | "Notice I never had you memorize a screen. I gave you an order: request, flow, receipt, issue, signature. Work it that way on any line, and you'll know what the record proves, what it doesn't, and who acts next. The mistake I'd watch for is reading 'received' as 'the section has it.' Those are two different facts." | Tee on camera. A five-step card builds on the side: Request, Flow, Receipt, Issue, Signature. |
| 11:40 to 12:15 | "Your turn. A line shows B-B with a ship date, and the section asks if they should buy it some other way. What do you say? Answer: tell them what the record shows, and take the buying question to your supply sergeant. Don't reorder in the system." | Full frame: the exercise card, then the answer card. |
| 12:15 to 12:40 | "You saw a 10, a 71 and an 18 today. Next week, I'll show you what every one of those prefixes tells you before you open a single screen. That's next." | Tee on camera. End screen with the Episode 2 card. |

### Description (draft)

> Presented with a synthetic voice and synthetic likeness of Terrance Veal, used with his consent.
> NCO Forge is independent and not affiliated with or endorsed by the U.S. Army, DoD or the GCSS-Army program office.
> All records are fictional training data; screens are training illustrations, not GCSS-Army screens.
>
> Before you reorder, find the first request. This lesson walks a 92Y clerk through ZPROSTAT and ZEDF to tell whether a request is open, shipped or received. Then it shows why a system receipt does not prove the section got it.
>
> 0:00 The toner never showed up
> 1:35 Order status report
> 3:05 Your call
> 3:25 Document flow
> 5:30 One fact changes
> 7:25 After the receipt
> 9:40 The status update
> 10:35 The check, in order
>
> Check every procedure against your current End User Manual Plus and your unit SOP.

### Before recording Episode 1

1. ZPROSTAT and ZEDF cannot be checked live (ruled 2026-12-07). They are named as published, with source, and no mock selection screen is shown (calendar v2 section 8). The record mocks keep the caption "labels to verify".
2. Check the MB51 columns for user and time on the SAP training system. ZMB59 is named only as published. Whether GCSS-Army shows times in GMT stays Likely (2.28 to 2.30).
3. Check on the SAP training system that Goods Recipient carries from the goods receipt to the goods issue, as standard SAP behavior.
4. Confirm whether your unit orders toner through GCSS-Army or GPC. If GPC, swap the item for one ordered through the SSA (batteries or cleaning supplies) and keep the script.
5. Confirm whether your SOP uses an issue log. If not, Record 7 becomes "the signed issue document your SOP requires."
6. Independence statement: ruled 2026-12-07; the wording is in the description above.
7. Confirm the voice-clone consent record is filed. The 2026-10-31 canon notes none was on file.
8. In YouTube Studio, under Attributes, set AI use to Yes (ruled 2026-12-07; YouTube renamed the old altered or synthetic content label).

---

## 6. Compliance flags for Tee (rulings, not decided here)

1. **Independence statement wording.** Ruled 2026-12-07: "NCO Forge is independent and not affiliated with or endorsed by the U.S. Army, DoD or the GCSS-Army program office."
2. **Voice-clone consent record.** The 2026-10-31 canon says the likeness consent is filed and no separate voice-clone consent record is. Settle it before Episode 1 publishes.
3. **Northrop Grumman.** Ruled 2026-12-07: never named, on camera or in any description.
4. **Teaching a DoD system publicly.** Everything here comes from public sources and fictional data. Confirm you are comfortable with the channel teaching transaction codes that public Army pages already name.
