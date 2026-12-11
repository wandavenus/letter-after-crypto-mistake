"""Write the Letter a Friend Needs After Their First Crypto Mistake.
Gate: 1-700 characters. The judge wants a short letter, not a lecture:
name how the mistake feels, pass on one honest earned lesson, encourage
without flattery, sound like someone who has been there, and end with
something to hold on to.

Angles drafted for this entry:
1. Tuition framing: the mistake is the fee everyone pays once; lesson is to
   read irreversible moves back out loud before confirming.
2. Seed-phrase scare: lesson about never typing secrets into a chat window,
   told through the writer's own near miss.
3. FOMO buy at the top: lesson that urgency is usually someone else's exit
   wearing a countdown timer.
4. Wrong-network send: lesson to send a small test amount first, framed as
   knocking before walking into a stranger's house.
5. Leverage liquidation: lesson that borrowed conviction evaporates faster
   than your own, with a gentler restart plan.
6. Scam airdrop click: lesson that free money with a deadline is a hook,
   and shame is the scammer's second weapon.

Pick: angle 1, because it works whatever the specific mistake was and the
single lesson (slow down and read it back out loud) is concrete enough to
use next time. The letter opens on the physical feeling, refuses to call
the friend careless, and closes with company rather than advice.
"""

import os

ENTRY = """Hey,

I know that sick, hollow feeling: staring at the screen, replaying the
click, wishing you could reach back ten seconds and grab your own hand.
I have been there. It does not mean you are careless; it means you just
paid the tuition everyone pays once.

Here is the one lesson worth keeping: slow is not the opposite of smart.
Before any move that cannot be undone, pause and read it back out loud,
checking the address like it is someone else's money. Boring, yes. It
will save you more than any tip ever will.

You are still here and still learning, and that is the whole game. I am
proud you told me. We will go slower together.

- Me"""


def main() -> None:
    # Gate guard: the letter must stay within the 700 character cap.
    assert 1 <= len(ENTRY) <= 700, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
