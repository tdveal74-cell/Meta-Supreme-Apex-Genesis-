# Deskline takeover and read-only monitor

Status record for the Deskline arc of 2026-12-04. Deskline is Tee's missed-call recovery setup offer for local service businesses, sold through systeme.io. It is kept separate from Operator Audit, SafeHarbor, WhatBroke and the Macon SEO/AEO lane.

## What Tee asked for

"Can you take over the systems.io business or adding an agent to run it." On cards he named Deskline, pasted a handover document and set the control level to fully autonomous. The fixed limits that stay in force regardless: mail only opted-in contacts, CAN-SPAM and unsubscribe, no SMS without consent, no cold outreach to bought or scraped lists, and Stripe, the domain confirm click, 2FA and key rotation stay with Tee. Every send, publish, price change or delete still goes to him on a card.

## What was read (read only, 2026-12-04)

The systeme.io public API (`https://api.systeme.io/api/`, header `X-API-Key`), through a network secret saved by Tee on the TQO cloud environment.

- The first key Tee made read his main systeme.io account: 1 contact, 0 tags, 0 funnels. Each systeme.io account has its own keys. The Deskline sub-account key replaced it. Funnel 7775397 being visible is the check that a key reads Deskline.
- Funnel 7775397, named "Deskline Opt-in" then an arrow then "Offer", four steps: opt-in `/9c583b98`, thank-you `/09767966`, order `/5081fa6e`, confirmation `/c2f5b2b3`.
- Offer 5480433 on product 3474820, sold by Stripe card per the offer's sale settings. Price plan 3530781: 49700 usd cents, one shot, tax behavior exclusive; the offer has tax not disabled. The order page discloses "plus any applicable tax" and a standard scope of one business, one number and one workflow.
- Automation rule 2503657, active: form subscribed, add tag. Tag `lead-missed-call`. Two contacts, both tagged, created 2026-11-05 between 6 and 8 PM ET, likely Tee's own tests (unverified).
- Zero campaigns, automation emails, newsletters, webhooks, coupons, courses, communities, booking events and SMS templates. The SMS phone-numbers read answered "Twilio account not found".
- The payment-methods read for usd lists Stripe card, Klarna, Apple Pay and Google Pay. That suggests Stripe is connected; only a test checkout by Tee settles it.

## What was built

1. `docs/deskline/DESKLINE_FOLLOWUP_AND_COPY_DRAFTS_2026-12-04.md`: three follow-up emails on the `lead-missed-call` tag (day 0, day 2, day 5), the thank-you block that replaces "Create Your Free Account", one opt-in disclosure line and a dash-free name for price plan 3530781. A fresh critic returned PASS-WITH-CONDITIONS with nine findings and no blockers; the order page claims were re-read live before acting and all nine were fixed. Merged as PR #508, merge commit `532daff`, after all five GitHub Actions jobs passed on head `ee618c7`.
2. n8n workflow `hPvXccBnE37KjhLK` "Deskline Monitor (read only)", 17 nodes, published at version `718b189c`. Read back after publishing: `active` true and `activeVersionId` equal to `versionId`. It reads seven systeme.io collections and the opt-in and order pages, writes one row to data table `deskline_receipts` (`nOb2OJTKOw5jxcCd`) and emails Tee on the shared SMTP credential `AgSGuaA2pnZsrZcJ` only on the first run or a finding the last emailed receipt did not carry. It never writes to systeme.io and never contacts a lead; receipts keep contact ids and counts only.
3. Test run 10987 succeeded: every finding matched the audit, row 1 written, first receipt emailed, `emailed` flipped to yes after the send. Test run 10988 succeeded: row 2 written, no email, which is the designed behavior for a repeated finding. The n8n credential `XvesPOcGQOQx5WN9` "Systeme.io" reads the Deskline sub-account.

## Not done, and why

- No email was loaded into systeme.io and nothing was sent to any lead. Sender authentication for tqohq.online, the footer postal address and unsubscribe link, and the reply-to address are unconfirmed, and turning the sequence on is a card.
- No page in systeme.io was edited. Tee pastes the thank-you block, the opt-in line and the price plan rename himself.
- The claude.ai systeme.io connector was not connected. If it is, it grants write access and is not on the outward gate list until that is ruled.

## Settled after the first draft of this doc (2026-12-04, about 04:05Z)

- Time zone: the server default could not be proved Eastern (the Build 12 feeder, which fires at 07:00Z daily, sets America/New_York on itself). On Tee's card the monitor's workflow setting `timezone` was set to America/New_York and read back. The setting lives on the workflow, not the version, so `activeVersionId` stayed `718b189c`. A check of the first scheduled run is set for 14:15Z; it should have fired at 12:40Z.
- The first receipt reached Tee's Gmail: one thread, subject "Deskline: first receipt", from and to Tee's own address.
- Sending domain DNS for tqohq.online, read over DNS-over-HTTPS: SPF is `v=spf1 include:_spf.google.com ~all` (Google only, no systeme.io include), DMARC is `p=none`, MX is Google. No DKIM record answered at the selectors tried (sio1, sio2, systeme, s1, s2, google, default, k1); systeme.io's selector is not known from here. Sender authentication for systeme.io is not complete on the SPF side, so Deskline mail from that address should not send until Tee adds the records systeme.io shows.

## Unverified

- Whether Stripe is connected, and whether tax is charged on top of $497. The tax fields above allow it; they do not show a tax is configured.

## Where the record lives

- Notion Thread Log page `42c68ff5-0db6-81ae-b79b-f02a6a34a38f`
- Drive `_Devon Core/CONTEXT-PILL-CORRECTIONS_2026-12-04-0339.md` (`15qGTAaNm4XZtWL_V2sEG1AoFgwpONbDa`)

## DEVON RECEIPT

```text
AREA: Money
TYPE: SYS_OPS
ARTIFACT: Deskline takeover: read-only systeme.io audit, follow-up and copy drafts, read-only n8n monitor
DATE: 2026-12-04
DECISIONS: Deskline runs fully autonomous inside fixed limits with no exception path, and every send, publish, price change or delete goes to Tee on a card; the agent runs in n8n; build both the follow-up drafts and the page copy fixes; the thank-you free block becomes paid setup copy with a "Request a setup review" button that opens an email scope request; consent is covered by an opt-in disclosure line; the read-only monitor is published (Tee, cards of 2026-12-04)
FINDINGS: no follow-up email of any kind exists, so leads are only tagged; the first API key read Tee's main account, not Deskline; the approved checkout button skipped the order page's written scope step; the first drafts stated $497 without the tax and standard scope the order page discloses; the price plan name carries an em dash; Stripe appears connected but is unverified
OPEN: Tee adds the systeme.io sender records for tqohq.online (SPF lists Google only); Tee pastes the thank-you block, opt-in line and price plan rename; Tee confirms sender auth, footer postal address and unsubscribe link, and reply-to; Tee runs a Stripe test checkout; whether tax is charged; load the three emails into systeme.io as drafts and put turning them on to Tee on a card; confirm the monitor's first scheduled run fired at 7:40 AM ET
STATUS: drafts merged as PR #508; monitor hPvXccBnE37KjhLK published and proved by test runs 10987 and 10988; nothing sent to any lead and nothing changed in systeme.io
TOKEN: dcp_claude_f18d1fd0d3e6a354456d28bfbbe62973b702de8f
```
