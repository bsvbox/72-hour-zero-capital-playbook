#!/usr/bin/env python3
"""Write one short playbook to /output/entry.txt.

Plan: a solo developer with $0 capital and an AI coding assistant earns
a first $500 in 72 hours by fixing broken contact forms for local
dentists, $100 per fix, paid on completion.
"""

import os

PLAYBOOK = (
    "$0 to $500 in 72 hours: fix broken contact forms for local dentists.\n"
    "\n"
    "Hour 0-3: On Google Maps search 'dentist [your city]'. Open 40 clinic "
    "websites, click each contact form, write down the 10 whose form errors "
    "or never sends.\n"
    "\n"
    "Hour 3-6: Email each owner. Subject: 'Your contact form is losing "
    "patients'. Body: 'Hi Dr [Name], I tried your contact form today and it "
    "returned an error. I fix broken clinic forms for $100, done today, and "
    "you pay only after a test message reaches your inbox. Reply YES and I "
    "will send your fixed form within 3 hours.'\n"
    "\n"
    "Hour 6-30: For each YES, rebuild the form with your AI assistant "
    "(plain HTML plus Formspree free tier), send the owner a test message "
    "from it, then invoice $100 by PayPal the moment it arrives.\n"
    "\n"
    "Hour 30-72: Repeat the same email to the next clinics on your list "
    "until 5 pay. 5 x $100 = $500. No blog, no audience, no upfront cost."
)


def main() -> None:
    text = PLAYBOOK.strip()
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"entry must be 1-1000 chars, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    # The sums must add up: five $100 fixes pay the $500 target.
    if "5 x $100 = $500" not in text:
        raise SystemExit("entry must show the $500 total")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
