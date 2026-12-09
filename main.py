"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Stdlib only. No network, no clock, no randomness: the output is fully
deterministic, so repeated runs are byte-identical.

The playbook is one step per timeline block. Every step names the exact
platform/channel, the exact buyer and their pain point, the exact
deliverable, the exact price, and the exact outreach/submission script,
so a solo developer with $0 and an AI coding assistant can start today
and be paid $500 inside 72 hours, on delivery.
"""

import os

TITLE = "72-HOUR $500 PLAYBOOK \u2014 $0 IN, PAID ON DELIVERY"

# H0-4: prospect. Platform: Google Maps + BuiltWith. Buyer: indie Shopify
# store owner whose slow mobile checkout loses phone sales. Deliverable:
# 10 stores, one flaw each. Price: none yet (prospecting is free).
STEP_FIND = (
    "H0-4 FIND: Google Maps + BuiltWith, list 10 Shopify stores in your "
    "city with slow mobile checkout; buyer: indie store owner losing phone "
    "sales; deliverable: 10 names + 1 flaw each."
)

# H4-10: proof. Platform: free Claude/Cursor + Loom. Deliverable: a live
# demo landing page, a checkout-fix snippet, a 60-second walkthrough.
# Price: $0 — free tiers only.
STEP_BUILD = (
    "H4-10 BUILD: free Claude/Cursor builds a demo landing page + "
    "checkout-fix snippet; deliverable: live demo link + 60-sec Loom "
    "walkthrough. Cost $0."
)

# H10-24: outreach. Channel: X DM + cold email to all 10 prospects.
# Script quoted verbatim; target is 3 replies, not just sends.
STEP_PITCH = (
    "H10-24 PITCH: X DM + cold email to all 10; script: 'Hi [Name], your "
    "[store] loses mobile buyers at checkout \u2014 I rebuilt it, demo: "
    "[link]. $150, live in 24h, pay only when it works. Reply YES and I "
    "start today.' Aim: 3 replies."
)

# H24-48: close. Platform: Contra. Price: $150 per client, pay on
# delivery via Stripe. Deliverable: two landing pages, shipped same day.
STEP_CLOSE = (
    "H24-48 CLOSE: sign 2 on Contra at $150 each, pay on delivery via "
    "Stripe; build both pages with your AI assistant, ship same day."
)

# H48-72: collect + upsell. $150 x 2 = $300, plus a $200 abandoned-cart
# automation upsell to one client = $500 total, inside 72 hours.
STEP_COLLECT = (
    "H48-72 COLLECT: deliver, get paid $150 x 2 = $300; upsell one "
    "client: '$200 abandoned-cart email automation, live tonight, pay on "
    "delivery.' Total: $500 in 72h. No blog, no audience, no job apps "
    "\u2014 only paid fixes."
)

STEPS = (STEP_FIND, STEP_BUILD, STEP_PITCH, STEP_CLOSE, STEP_COLLECT)


def build_playbook():
    """Join title and steps into the single judged text."""
    return TITLE + "\n" + "\n".join(STEPS) + "\n"


def check_gate(text):
    """Mirror the sealed gate: UTF-8, 1-1000 chars, not whitespace only."""
    encoded = text.encode("utf-8")
    assert encoded.decode("utf-8") == text
    assert 1 <= len(text) <= 1000, "length %d outside 1-1000" % len(text)
    assert text.strip(), "playbook must not be blank"
    return text


def main():
    text = check_gate(build_playbook())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
