import os

# Candidates drafted and dueled (voice / week-of-neglect / tightness):
# 1. day 7 without water. the cactus just whispered 'told you so'...
# 2. I have dropped three leaves as a warning. The fourth has your name on it.
# 3. You watered yourself 47 times this week. I counted. From the windowsill. Dying.
# 4. congrats, I'm now 90% dust. the other 10% is texting out of spite
# 5. I've started photosynthesising your excuses. Still dying, but with notes.
# 6. A week. You walked past me with a full glass of water 14 times. Fourteen.
# 7. I'm not mad, I'm just a brown stick in a pot now. No, I'm mad.
# 8. the soil cracked. I cracked. you were watering your skincare routine
# 9. Fun fact: you own a watering can. It's right there. Next to my corpse.
# 10. Day 7: I identify as a tumbleweed now. Please respect my journey and HELP
# First pick was #6, but on re-duel #3 wins: counting the owner's own
# drinks is sharper guilt, the windowsill pins the plant's viewpoint,
# and ending on the single word "Dying." lands harder read aloud.
TEXT = "You've watered yourself 47 times this week. I counted from the windowsill. Dying."


def main():
    assert 1 <= len(TEXT) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
