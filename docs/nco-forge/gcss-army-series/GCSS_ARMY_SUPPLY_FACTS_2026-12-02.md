# GCSS-Army supply facts from PUBLIC sources (research for the supply video series)

Prepared for: Terrance (Tee) Veal, via Devon and Thoth
Prepared: 2026-12-02 (America/New_York). All access dates below are 2026-12-02.
Scope: public, unrestricted sources only. Nothing here was copied from a CUI, FOUO or distribution-limited page. No CAC site was logged into. Nothing was filed to Drive.

## How to read the grades

- Verified = stated by a public primary source (Army or program office page or publication) that I read or that a search index returned as page text. Version stamp given.
- Likely = older, undated, third-party hosted, or secondhand (YouTube creators, Reddit, study sites). Probably right, but Tee should confirm.
- Needs CAC = not found in any public source. Tee confirms against the End User Manual Plus (EUM+) or the live system himself.
- FACT = what a source says. INFERENCE = my reasoning from facts. They are labeled separately.

## Reach limits you should know about (they affect the grades)

- The box cannot reach gcss.army.mil (DNS resolves to a non-routable address) and the web fetch tool timed out (HTTP 504) on every gcss.army.mil URL. For gcss.army.mil pages I therefore only have the page text that a public search index returned. I did not see the page layout, links or videos themselves.
- YouTube allowed metadata and a few auto-captions, then started a bot check (HTTP 429 and "sign in to confirm you are not a bot"). I did not use cookies or any workaround. Captions were retrieved for 3 videos (S14, S15, S16). Other videos are cited by title, date and run time only.
- Search engine summaries sometimes offered field names (for example "Qty GR", "Ordered Qty") with no matching primary source. I did NOT use them. See item 2.11.

---

# PART 2 (TOP PRIORITY): Unit supply order history and receipt

## 2A. Bottom line (five lines)

1. Check status of a submitted request: ZPROSTAT (Order Status Report) is the standard report, with ZEDF (Extended Document Flow) to follow the document chain. Verified for existence and purpose (2016 to 2017 Army-published and program-office sources). Still current in Dec 2026: Likely.
2. VL06I (Inbound Delivery Monitor) is NOT replaced as far as any public source shows. Army G-4 guide (2017), program guide (2016), 2018, 2021, 2023 tutorials, and videos dated 28 Oct 2025 and 14 Aug 2026 (titles only) all still use it. Still current: Likely. It only lists deliveries after the SSA posts goods issue (18-series), so it is a pickup and receipt list, not a status list for every request.
3. Receipt step: in VL06I choose "For Goods Receipt", select the delivery, post goods receipt (partial receipt is possible); or AIT on the hand-held. Posting closes the inbound delivery and raises on-hand in the unit's Provisions SLoc (Verified for the effect, Likely for the button-level steps). VL32N was not found in any public GCSS-Army source (Needs CAC).
4. Who received it and when: a material document list (ZMB59 or MB51) shows movements in a SLoc; exact user and date/time field labels are not public (Needs CAC). System time stamps are in GMT (Likely, so convert for any on-screen time).
5. Issue from supply room to a section: the system can record it (reservation with a Goods Recipient field, then a goods issue from the Provisions SLoc; sub-hand receipt SLocs for durable property). Likely. Whether your unit also requires paper or a local sign-off is local SOP: Needs CAC. Policy (AR 710-4, 15 Apr 2026) allows system-generated hand receipts.

## 2B. Detailed findings (each with grade and source IDs; source list is at the end)

### 2.1 Status of a request already submitted

| # | Claim | Grade | Sources |
|---|-------|-------|---------|
| 2.1 | FACT: ZPROSTAT "Order Status Report" lists open or closed orders, searchable by Plant and Storage Location, date range, and material, "to view the status of an order (is the material in-transit or has it been received) and Unit reconciliation", with an extended document flow view. Lesson is written for the SSA/materiel management role but the same report appears in the unit supply list. | Verified | S3, S6 (sec 5.1), S5 |
| 2.2 | FACT: ZPROSTAT replaced the SAMS-E Document Control Register (DCR); shows funded PRs and the unit-level purchase number. | Likely | S12, S7 |
| 2.3 | FACT: ZPROSTAT is the unit supply replacement for the legacy PBUSE "Active Activity Register" (Post Go-Live guide table, Feb 2016). | Verified (2016 version) | S6 |
| 2.4 | INFERENCE: ZPROSTAT is still the right first answer in Dec 2026. No public source dated 2026 confirms it; the newest relevant items I found are titles only (Chief Young "Tracking Part Status", 2023-01-14; GCSS ARMY HACKS "Understanding ZPROSTAT", 2021-07-07). | Likely | S17 |
| 2.5 | FACT: ZEDF (Extended Document Flow) shows the progressive history of an order; "the request has been filled and shipped when the 18 series Inbound Delivery is displayed in ZEDF." You enter one document type (for example the DoD document number) to list the flow. | Verified (WBT lesson), Likely (usage detail from S7) | S3, S7 |
| 2.6 | FACT: Supplementary views named in the Army G-4 pocket guide and a third-party hosted T-code list: MD04 (stock/requirements list: PR, STO, PO history), ME23N (display PO/STO, "GCSS Unit Order 71#"), MMBE (stock overview), MB25 or MB25N (reservation list), ME5A (list of purchase requisitions, in ZPARK or release strategy), YOSTAT (procurement status log, in the WBT lesson), ZRRR (order status, maintenance side). Names are in the 2017 Army guide; the one-line descriptions come from S7/S12. | Likely | S5, S7, S3, S12 |
| 2.7 | FACT: Transactions you asked about that I could NOT find described for unit-level order history in any public GCSS-Army source: IW39 (not listed; IW37N is listed for parts received not installed, IW38 to change work orders, IWBK for material availability); "ZPRSTAT" (no such code found, likely a typo for ZPROSTAT); ME2N (not listed in the Army sources I read). | Needs CAC | S5, S6, S7 |
| 2.8 | FACT: A document number prefix tells you the stage: 10 = purchase requirement (PR), 18 = inbound delivery (IBD), 45 = standard PO, 71 = unit request or turn-in (STO), 80 = outbound delivery, 22 = property book PO, 60 = property book PR/"wants", 00 = transfer order. Published by ASC (Rock Island) 2019-10-23. | Verified | S10 |
| 2.9 | SOURCES DISAGREE: material-document prefixes 49/50. S10 says 49 = inventory loss, 50 = inventory gain. S9 (Smart Book, undated, National Guard trainers) says 49 = goods issue, 50 = goods receipt. Do not script either meaning until Tee checks. | Needs CAC | S10, S9 |
| 2.10 | FACT (secondhand, Dec 2019 Reddit post by an XO): on the Equipment Status Report the "Ref Doc" 70-series number turns into an 18-series number when the part is inbound at the SSA; entering the DoD document number into ZEDF shows the associated PR. Same post orders the steps (reservation, PO, ZPARK, PR) differently from the official lesson (S2: work order, PR, funds check, release strategy, STO). Treat the Reddit ordering as wrong, the 18-series and ZEDF points as plausible. | Likely | S13 vs S2 |

### 2.2 VL06I: still current, or replaced?

| # | Claim | Grade | Sources |
|---|-------|-------|---------|
| 2.11 | FACT: VL06I is the Inbound Delivery Monitor. It "display[s] list of all material ready for pickup at the SSA (71's from SSA and 45's from National)". The WBT lesson says the PGI at the SSA "triggers GCSS-Army to create an inbound delivery to the requesting Unit" and the clerk "can check the Inbound Delivery Monitor to determine what material is waiting for pickup." | Verified (purpose) | S2, S5, S7 |
| 2.12 | INFERENCE from 2.11: VL06I will NOT show a request that the SSA has not yet issued (no 18-series yet). For "where is my request?" before that point use ZPROSTAT, ZEDF or MD04. | Likely (inference) | S2, S3 |
| 2.13 | FACT: Army G-4 pocket guide lists "INB DEL - VL06I W/UNIT SLOC" and "INB DEL TO SSA - VL06I W/SSA SLOC". (File stamp 9/21/2017.) | Verified (2017) | S5 |
| 2.14 | FACT: The Coppage tutorial (2018-10-23, promo cut of a paid lesson) says: "from the unit supply menu we select reservation management and then we're going to select the transaction code VL06I for your inbound deliveries or goods receipts." | Likely | S14 |
| 2.15 | FACT: Later creators still use it. GCSS ARMY HACKS (2021-06-04): menu path Unit Supply menu, Reservation Management, then Inbound Delivery; or type VL06I in the command field; filter by storage location (the Provisional SLoc) or shipping/receiving point. Chief Young (2023-01-15): VL06I, then "For Goods Receipt", enter the SLoc, execute. | Likely | S15, S16 |
| 2.16 | FACT (titles and dates only, content not retrieved): "EP 9 VL06I Parts Pick up GCSS-ARMY" by Maintenance UN, 2025-10-28, 7:30; "Power BI for Army Maintenance, Using VL06I to Forecast Parts and Track Inbounds" by Chief TV Help, 2026-08-14, 7:23. These show VL06I is still being taught as of August 2026. | Likely | S17 |
| 2.17 | No public source says VL06I was replaced. The Army has announced a My Workplace UI5 screen layer (article dated 2023-03-28 per search result; page itself did not load) with tiles for inventory work, and a move toward S/4HANA is reported in 2025 to 2026 acquisition material. I found no public statement that a tile replaces VL06I or ZPROSTAT. Whether your unit's current build still shows the Unit Supply menu path above: Needs CAC. | Needs CAC | S11 |

### 2.3 Fields: requested qty, received qty, status, document or delivery number

| # | Claim | Grade | Sources |
|---|-------|-------|---------|
| 2.18 | FACT: ZPROSTAT shows the "PO DOD Document number, Status from SSA, Estimated Shipping date" (third-party hosted T-code list, undated). | Likely | S7 |
| 2.19 | FACT: Supply status and advice codes (examples: BA item processed for release, BB backordered, BQ cancelled at request of requisitioner, CA rejected, DG shipment confirmed) are listed in the Army G-4 pocket guide (2017) and the WBT lesson (BA, BB, BK). | Verified | S5, S3 |
| 2.20 | FACT: A partial goods receipt is possible when the delivery is short; the 2021 creator advises doing a partial receipt so "the SSA will be tracking that you didn't actually receive the full quantity on the MRO". Also lists the VL06I "Created on" column versus delivery date, and that layouts can be saved. | Likely | S15 |
| 2.21 | The exact on-screen column labels for requested quantity, received quantity and status in ZPROSTAT, and the delivery quantity fields in VL06I, are not in any public source I could read. Do NOT script label text such as "Qty GR" or "Ordered Qty" (search-engine summaries offered those; no primary source). Get a screenshot from the live system or EUM+. | Needs CAC | none |

### 2.4 Goods receipt posting

| # | Claim | Grade | Sources |
|---|-------|-------|---------|
| 2.22 | FACT: "A Post Good Receipt for inbound deliveries closes the inbound delivery and increases the on-hand quantity in the Provisions SLoc." The WBT lesson: "When the material is picked up at the SSA, a Goods Receipt is executed by the receiving Unit. The Unit clerk picking up the material enters the DoD Doc number and verifies the information for the material being picked up." | Verified | S6 (sec 5.3), S2 |
| 2.23 | FACT: Button path in VL06I: "For Goods Receipt", enter SLoc, execute, select line(s), post goods receipt; do it before leaving the SSA. Items can also be received on the hand-held with transaction AIT ("Post Goods Receipt (PGR) - Customer Pick-up"); managers authorize users for AIT with ZAIT. | Likely | S16, S15, S7 |
| 2.24 | FACT: Movement types named for MIGO: 101 = goods receipt for a PO from or into the SSA ("the movement conducted when an item is Post Goods Receipted"); 643 = transfer to customer ("when the SSA issues you the item into your bin"; the 2017 Army guide labels 643 "GR at the unit"); 501 with reason 243 = receipt without PO, found on installation (FOI); 905 = walk-through receipt from a GCSS-Army SSA; 311 = transfer between SLocs. The two sources label 643 differently. INFERENCE: 643 is posted by the SSA side and 101 by the unit receipt. | Likely | S7, S5, S6, S9 |
| 2.25 | FACT: Non-expendable items ordered by the PBO come in as 22-series dedicated orders; Coppage says you need the commander's sub-hand receipt number to receive them, and you should have the item in hand before you post the receipt. Same VL06I path. | Likely | S14 |
| 2.26 | VL32N (standard SAP inbound delivery change/post) and a "unit-level receipt transaction" other than VL06I/AIT/MIGO: not found in any public GCSS-Army source. VL33N appears in S7 only as the way to delete an inbound delivery when the SSA PGI'd to your SLoc in error. | Needs CAC | S7 |
| 2.27 | FACT (policy context): AR 710-2 (1 July 2024, Change 001 on 21 Nov 2024) adds a "goods receipt reconciliation" requirement (para 5-3) so goods that were shipped and paid for but never posted as received get resolved; SSA commanders process receipts within 24 hours (chap 4). This is why accurate receipt posting matters. | Verified | S19 |

### 2.5 Where a posted receipt shows who received it and when

| # | Claim | Grade | Sources |
|---|-------|-------|---------|
| 2.28 | FACT: ZMB59 "Material Document List" is described as "Use this to monitor movements within an SLoc. Check to see if clerk issue parts, turn-ins, parts picked up, checking all movement types. Put in the movement type to check." MB51 (Material Document List) and ZMB59 (Material Document List History) both appear in the Army G-4 guide. | Likely (S7); Verified that both transaction names exist in the 2017 Army guide (S5) | S7, S5 |
| 2.29 | FACT: "GCSS-Army date/time stamps are logged using the GMT clock" (Smart Book, undated). INFERENCE: any time a script reads off a screen will be in GMT, not local. | Likely | S9 |
| 2.30 | INFERENCE (standard SAP behavior, NOT confirmed for GCSS-Army screens): a material document header normally carries the posting user name and entry date and time, which is what the "who and when" answer would come from. I found no GCSS-Army source that names the exact column labels. | Needs CAC | none |
| 2.31 | FACT (weak): the 2021 GCSS ARMY HACKS video ends by promising a video on how to track which person did a transaction in the system, so such a view exists in some form. The follow-up video was not retrieved. | Likely | S15 |

### 2.6 Does the system record the issue from the supply room to the requesting section?

| # | Claim | Grade | Sources |
|---|-------|-------|---------|
| 2.32 | FACT: A supply request by a platoon, section or individual is a manual reservation (MB21); "Use the Goods Recipient field to identify who the materials are for." Materials are consumed from the Provisions SLoc with a goods issue (MIGO "Other", movement 201, or an issue to the reservation); standing supply-room reservations are also described. (Post Go-Live guide, 3 Feb 2016, Wave 2.) INFERENCE: the Goods Recipient field and the goods issue are the system's record of "issued to that section." | Likely (2016 document, third-party host) | S6 (sec 5.4 to 5.6), S7 |
| 2.33 | FACT: Durable and non-expendable property is assigned by moving it to a Sub-Hand Receipt SLoc (MIGO 311, reason 0002), and sub-hand receipt SLocs are renamed for the section or person; TDA units use equipment packages (ZEPA). So hand receipts and sub-hand receipts live in the system. | Likely (2016) | S6 (sec 5.2) |
| 2.34 | FACT: Army policy allows this. AR 710-4 (15 Apr 2026) para 1-8: units "use the assigned approved APSR for all processes"; APSRs "are not required to directly duplicate paper or forms-based manual processes"; "Hand receipts may include APSR system-generated forms, or DA Form 2062 ... in hard copy when permitted." GCSS-Army is an APSR (INFERENCE from the APSR language; the regulation text I read does not name GCSS-Army in these paragraphs). | Verified (policy), inference for GCSS-Army name | S20 |
| 2.35 | FACT (paper side, still a reference for manual or outage procedures): DA Pam 710-2-1 (1 Dec 2016) has the customer acknowledge receipt on the issue document (DD 1348-1A block 7, DA 2765-1 block V, DA 3161 block 15) and uses DA Form 1687 for people authorized to sign. That pamphlet is NOT in the current APD list for the 710 series (see 2.37), so do not cite it as current. | Likely | S22, S21 |
| 2.36 | Whether your own unit also requires a paper or signed local issue record from supply room to section on top of the system entry: local SOP. | Needs CAC | none |
| 2.37 | FACT: Publication status as of 2026-12-02 from the Army Publishing Directorate series listing: AR 710-2 ACTIVE 07/01/2024 "Secondary Item Policy and Retail Level Management" (replaced the 28 March 2008 "Supply Policy Below the National Level"); AR 710-4 ACTIVE 04/15/2026 "Property Accountability"; PAM 710-2-2 ACTIVE 07/01/2024; DA PAM 710-2-1 is NOT in the list of six active 710-series items. AR 710-2's own summary of change says unit organizational supply content moved to AR 750-1 and DA Pam 750-1 (both dated 04/29/2026), while AR 710-4 chapter 4 is titled "Organizational Supply Operations". Which one now carries the unit supply paragraphs you want to cite: pull the paragraphs yourself from armypubs. | Verified (dates); Needs CAC for which paragraph governs | S19, S20, S21 |

---

# PART 1: Common Core "Functional Flow" videos

| # | Claim | Grade | Sources |
|---|-------|-------|---------|
| 1.1 | FACT: The public GCSS-Army Training "Common Core" page lists six headings with these items: GCSS-Army Structure (GCSS-Army Basic Structure; Modular Management Structure); **Functional Flow (Item is on hand @ SSA; Item is not on hand @ SSA)**; Master Data Configuration (How System Configures and Accesses Master Data); Logging On (Logging On and Basic Navigation); Favorites and Variants (Creating Favorites and Variants); Common Tools (Practical Use of Common Tools). The exact titles "Item is on hand @ SSA" and "Item is not on hand @ SSA" are confirmed. Page text only (via search index; I could not load the live page). | Verified (titles) | S1 |
| 1.2 | Run times for the two videos. Not found in the page text. No YouTube, DVIDS or archive.org copy under those titles surfaced (YouTube title search returned unrelated videos; archive.org was offline for the CDX query). | Needs CAC | S1 |
| 1.3 | Screen sequence inside the two videos (transaction or menu, fields, split). Not public. | Needs CAC | S1 |
| 1.4 | Linked job aid or PDF with date or release. None visible in the page text. | Needs CAC | S1 |
| 1.5 | FACT: A related public WBT lesson (Process a Material Through GCSS-Army, "Material Is on Hand at the SSA") gives this process-flow sequence: work order, purchase requisition (next MRP run), verify funds (budget officer, ZPARK), workflow release strategy, stock transport order (STO) on next MRP run, "On Hand?" check, outbound delivery and transfer order, post goods issue (SSA reduces inventory), inbound delivery created for the unit, goods receipt by unit clerk (enters DoD doc number), goods issue to the work order. That lesson uses a maintenance work order as its example. INFERENCE: the Common Core video likely follows this same flow, but I cannot confirm the videos' content. | Verified (the lesson's text); Likely (that the videos match) | S2 |
| 1.6 | Where "on hand" and "not on hand" split: at the "On Hand?" check. If in stock at the SSA, GCSS-Army creates the outbound delivery and transfer order. If not, the SSA orders from National with a 45-series PO (the SSA-level lesson describes the PO passed to National, soft pegging to the unit's open STO, and 18-series inbound delivery as the sign it shipped). Study-site snippets agree ("if NOT on hand at the SSA, it is ordered from National"; not copied). | Likely | S2, S3, S23 |

---

# PART 3: Roles

| # | Claim | Grade | Sources |
|---|-------|-------|---------|
| 3.1 | FACT: Unit Supply Specialist role: "use GCSS-Army to perform and manage inventories and order provisional supplies for assigned UICs"; course topics include the Unit Supply Menu, Property Management, Inventory Process, Non-Standard Materials, Component Management and PB01 work orders. Target students: primary unit supply personnel, 92Y, 920A, 920B. (CATC Unit Supply Course LOG 73A, catalog 18 May 2023.) | Verified | S18 |
| 3.2 | FACT: Commander role: "approve and disapprove dispatches, approve and disapprove SARP, review the recoverable and repairable report, monitor their Primary and Sub-hand receipts, and view unit stocks." (CATC Commander's Course LOG 78A, 4 hours.) INFERENCE: posting receipts and cancelling requests are not listed as commander tasks. | Verified (what is listed) | S18 |
| 3.3 | FACT: The unit clerk who picks up material posts the goods receipt (WBT lesson). | Verified | S2 |
| 3.4 | FACT: Managers use ZAIT to create AIT users and give them permission to post goods receipts from the SSA on the hand-held. | Likely | S7 |
| 3.5 | FACT: The WBT lesson says the Plant Maintenance clerk creates work orders and checks the inbound delivery monitor; the budget officer reviews funds. Role names inside the unit supply menu (clerk versus supply sergeant versus S4) for "view order history" are not defined in any public source I found. The GCSS-Army Graphic Training Aids page lists three Unit Supply aids (Unit Supply Clerk 1.32 MB, Unit Supply Sergeant (NCO) 1.07 MB, Unit Supply S4 OIC/NCOIC 1.11 MB). I did not open the PDFs (page unreachable from the box); they are the best next public source and should be checked for markings before use. | Needs CAC | S4 |
| 3.6 | FACT: Cancelling a request: reservation quantity is changed or deleted with MB22 (Likely, S7); PO or STO modification or cancellation is requested with ME22N and sent to National for approval (SSA-level lesson, Verified); reservation quantity set to zero through the Funds Manager or Release Strategy Manager appears as "cancelled" on IWBK (Likely, S8). Which unit role may do each in the unit supply menu: Needs CAC. | Verified (ME22N process, SSA-level); Likely (MB22); Needs CAC (unit role) | S3, S7, S8 |
| 3.7 | Role-to-authorization mapping documents exist (a HQDA EXORD annex on GCSS access administrators appears in a study-site listing marked UNCLASSIFIED/CUI). I recorded only that it exists and did not read or copy it. | Needs CAC | S23 |
| 3.8 | Paper roles: DA Form 1687 lists persons authorized to receive and sign for supplies (dual digital and manual signature, Pam 710-2-1 para 2-28f). Status of that pamphlet: see 2.37. | Likely | S22 |

---

# PART 4: Version stamps (also see Sources)

- No public source I found states the GCSS-Army software release or build tied to any procedure above. A release stamp for Tee's own screens: Needs CAC.
- Per-source stamps are in the Sources list. The newest primary-source stamps: AR 710-4 (15 Apr 2026), AR 710-2 (1 Jul 2024, Change 001 on 21 Nov 2024), CATC catalog (18 May 2023). The newest procedure-level GCSS-Army sources are tutorials (2021 to 2026) and an Army G-4 guide (2017); the Army program guides (2016) are the oldest.

---

# Sources (title, publisher, date or version, URL, accessed 2026-12-02)

| ID | Title | Publisher | Date or version | URL | Notes |
|----|-------|-----------|-----------------|-----|-------|
| S1 | GCSS-Army Training: Common Core | GCSS-Army Product Office, gcss.army.mil | Undated page; read on 2026-12-02 | https://www.gcss.army.mil/Training/CommonCore | Text via search index only; live page unreachable |
| S2 | 03_LessonProcessFlow (Process a Material Through GCSS-Army overview) | GCSS-Army WBT, gcss.army.mil | Undated | https://www.gcss.army.mil/Training/education/WBTLessons/Process_Material/page20477.html | Text via search index |
| S3 | III1_07_POs and STOs (Materiel Management Overview) | GCSS-Army WBT, gcss.army.mil | Undated | https://www.gcss.army.mil/Training/education/WBTLessons/Materiel_Management_Overview/page223646.html | Text via search index |
| S4 | GCSS-Army Graphic Training Aids (Unit Supply Clerk, Sergeant, S4 PDFs) | GCSS-Army, gcss.army.mil | Undated page | https://gcss.army.mil/Training/GTA | PDFs not opened |
| S5 | PRODUCTHIP Pocket Guide, GCSS-Army Cheat Sheet | U.S. Army Logistics, G-4 (api.army.mil) | PDF footer stamp 9/21/2017 | https://api.army.mil/e2/c/downloads/495919.pdf | Read in full |
| S6 | GA-E550-MN-025: Wave 2 Post Go-Live Activity (PGLA) Guide, Contract W91QUZ-07-D-0005/0001 | Prepared for PM GCSS-Army (contractor) | 02/03/2016 | https://ordoteststorageaccount.blob.core.windows.net/cohort-website/GCSS-Army%20Post%20Go-Live%20Activity%20Guide.pdf | Third-party hosted copy; scanned for CUI, FOUO, distribution markings: none found |
| S7 | Term, Transaction Code Description and Use (Maintenance) | Unknown author; same third-party host | Undated | https://ordoteststorageaccount.blob.core.windows.net/cohort-website/GCSS-Army%20Maintenance%20T-Code%20Definitions%20Reference.pdf | No markings found; Likely grade |
| S8 | Maintenance Management (GCSS-Army reference) | Unknown author; same host | Undated | https://ordoteststorageaccount.blob.core.windows.net/cohort-website/GCSS-Army%20Maintenance%20Management%20Reference.pdf | Via search snippet only |
| S9 | GCSS-Army Maintenance Smart Book | "Select content provided by NG Master Trainer and Instructors"; same host | Undated (mentions Internet Explorer, so older) | https://ordoteststorageaccount.blob.core.windows.net/cohort-website/GCSS-Army%20Maintenance%20Smart%20Book.pdf | Read in full |
| S10 | GCSS-Army: Deciphering Document Numbers | ASC Rock Island (ascrad.army.mil) | 2019-10-23 | https://www.ascrad.army.mil/News/Article/1996584/gcss-army-deciphering-document-numbers/ | Via search index |
| S11 | GCSS-Army: Introducing My Workplace UI5 | ASC Rock Island (ascrad.army.mil) | 2023-03-28 (per search result; page returned HTTP 400) | https://www.ascrad.army.mil/News/Article-Display/Article/3342868/gcss-army-introducing-my-workplace-ui5/ | Not read directly |
| S12 | The Leader's Guide to Creating a Daily Maintenance Battle Rhythm | From the Green Notebook (MG Broadwater, COL Disney, MAJ Trujillo) | 2020-08-25 | https://fromthegreennotebook.com/2020/08/25/the-leaders-guide-to-creating-a-daily-maintenance-battle-rhythm/ | Via search index |
| S13 | "I can't sleep, so here's a Lost LT's Guide to Maintenance and Supply, Part I" | Reddit r/army (user post) | About Dec 2019 (page shows "7y ago"; exact date not retrieved) | https://www.reddit.com/r/army/comments/eb3khp/i_cant_sleep_so_heres_a_lost_lts_guide_to/ | Secondhand |
| S14 | GCSS Army Receive Non X Orders Tutorial (promo) | YouTube, Cisco Coppage LLC | Uploaded 2018-10-23, 1:52 | https://www.youtube.com/watch?v=dBtXUBvqN5A | Auto-captions read. Paid lesson list at https://www.ciscocoppagellc.com/ordering ("Receive Supplies" 03:58) not viewed |
| S15 | GCSS-ARMY HACKS (Post Goods Receipts also known as VL06i) | YouTube, GCSS ARMY HACKS | Uploaded 2021-06-04, 9:43 | https://www.youtube.com/watch?v=jCd6S2NTQRw | Auto-captions read |
| S16 | Post Goods Receipt / GCSS-Army | YouTube, Chief Young | Uploaded 2023-01-15, 4:36 | https://www.youtube.com/watch?v=-iRE4u_XWoc | Auto-captions read |
| S17 | Titles and dates only (captions blocked): "EP 9 VL06I Parts Pick up GCSS-ARMY" (Maintenance UN, 2025-10-28, 7:30, 4t7bz_vN-yo); "Power BI for Army Maintenance, Using VL06I to Forecast Parts and Track Inbounds" (Chief TV Help, 2026-08-14, 7:23, G-rLZvvlEGc); "Tracking Part Status / GCSS-Army" (Chief Young, 2023-01-14, 4:46, 4dCjj3zXVME); "GCSS ARMY - Understanding ZPROSTAT (Order Status Report)" (GCSS ARMY HACKS, 2021-07-07, 8:22, FpfXWO3ePfs); "GCSS Army Unit Supply Menu Tutorial" (Cisco Coppage LLC, 2018-02-15, 20:09, 5sVbeI-5t6Y); "Unit level Consumption in GCSS-Army" (Soulja Talk The Podcast, 2025-03-13, 2:38, kMr2VEbb7lo) | YouTube | as listed | https://www.youtube.com/watch?v=<id> | Content not read; worth Tee viewing |
| S18 | CATC Course Catalog (Unit Supply LOG 73A; Commander's Course LOG 78A) | 7th Army Training Command, CATC | 18 May 2023 | https://www.7atc.army.mil/Portals/17/Documents/CATC/CATC%20COURSE%20CATALOG%2018%20MAY%202023%20%20FINAL.pdf | Read |
| S19 | AR 710-2, Secondary Item Policy and Retail Level Management | HQDA, Army Publishing Directorate | 1 July 2024, effective 1 Aug 2024; admin revision 21 Nov 2024 | https://armypubs.army.mil/epubs/DR_pubs/DR_a/ARN42437-AR_710-2-001-WEB-2.pdf | UNCLASSIFIED; supersedes 28 March 2008 edition |
| S20 | AR 710-4, Property Accountability | HQDA, Army Publishing Directorate | 15 April 2026, effective 15 Apr 2026 | https://armypubs.army.mil/epubs/DR_pubs/DR_a/ARN46195-AR_710-4-000-WEB-1.pdf | UNCLASSIFIED; supersedes 26 Dec 2023 edition |
| S21 | APD Series Details, 710 (Inventory Management) and 750 (Maintenance of Supplies and Equipment) | Army Publishing Directorate | Listing as read 2026-12-02 | https://armypubs.army.mil/ProductMaps/PubForm/Series_Details.aspx?SERIES_ID=710 and ...SERIES_ID=750 | Source for 2.37 |
| S22 | DA Pam 710-2-1, Using Unit Supply System (Manual Procedures) | HQDA | 1 December 2016 (supersedes 31 Dec 1997) | https://safety.army.mil/Portals/0/Documents/ON-DUTY/EXPLOSIVESSAFETY/Standard/DA-PAM-710-2-1_Using-Unit-Supply-System-Manual-Procedures_1December2016.pdf | UNCLASSIFIED; copy on safety.army.mil; not in APD active list (see 2.37) |
| S23 | Study-site and exam listings (Course Hero, College Sidekick) | Third party | Undated | https://www.coursehero.com/sitemap/schools/4624-United-States-Military-Academy/courses/7740907-MANDITORY101/ ; https://www.collegesidekick.com/study-docs/27858109 | Titles only; nothing copied. One listing is marked UNCLASSIFIED/CUI: existence and title only recorded. |

---

# Needs CAC checklist for Tee (confirm on the live system or in EUM+)

1. Does your current build still show Unit Supply menu, Reservation Management, Inbound Delivery for VL06I? Any My Workplace tile that replaces VL06I or ZPROSTAT? (2.17)
2. The exact column labels in ZPROSTAT and VL06I for requested qty, received qty, status, document or delivery number. A screenshot is ideal. (2.21)
3. The exact "For Goods Receipt" and post button labels, and whether partial receipt is offered the same way today. (2.23, 2.20)
4. Is there a unit-level receipt transaction other than VL06I, AIT and MIGO (for example VL32N)? Which MIGO movement type (101 or 643) the unit's receipt posts. (2.24, 2.26)
5. In ZMB59 or MB51, which columns show who posted the receipt and the date and time, and are times shown in GMT? (2.28 to 2.30)
6. Material document prefix meanings for 49 and 50 (two sources disagree). (2.9)
7. Does Goods Recipient on the reservation carry through to the goods issue document, and does your unit also require a paper or signed local issue record to the section? (2.32, 2.36)
8. Which unit supply role (clerk, supply sergeant, S4/commander) can view order history, post a receipt, and cancel a request in your unit's role set. (3.5, 3.6, 3.7)
9. Open the three Unit Supply graphic training aid PDFs on the GCSS-Army GTA page (check markings first). (S4)
10. Common Core videos: run times, screen sequence, where the two flows split on screen, and any linked job aid with its date. (1.2 to 1.4)
11. Which regulation paragraph you want to cite for unit-level supply (AR 710-2, AR 710-4 chap 4, AR 750-1 or DA Pam 750-1; DA Pam 710-2-1 is not in the active list). (2.37)
12. The GCSS-Army release or build shown in your system, for the version stamp. (Part 4)
