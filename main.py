"""Write the shift script to /output/entry.txt (gate: 1-1000 characters)."""

import hashlib
import os

EXPECTED_BYTES = 945
EXPECTED_SHA256 = "2ebb1f6a151d41e36bde26f80b27900bd6bb26febc239e624cbff08dfe6ec0f9"

ENTRY = """Seal & Steam sells replacement gaskets for home espresso machines.
Job: rewrite three checkout errors — 41 card declined, 42 address incomplete, 43 gasket sold out — so nobody has to guess.
First work:
41: Your card was declined. Try another card.
42: Your address is incomplete. Check it and try again.
43: This gasket is out of stock. Choose another.
Shift lead, 57/100: "Clear, and a locked door. Each line drops the order. Say what is kept, what was not charged, and the one next step."
Second work:
41: Card declined — nothing was charged and your basket is saved. Try another card, or ask your bank why it refused.
42: Address incomplete — your basket is saved. Fill in the highlighted line; we cannot post the gasket without it.
43: That gasket just sold out — nothing was charged. Join the restock list, or pick another size below.
Shift lead, 92/100: "Now every dead end keeps the order and points one way out. You're hired."
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    raw = ENTRY.encode("utf-8")
    assert len(raw) == EXPECTED_BYTES, len(raw)
    assert hashlib.sha256(raw).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
