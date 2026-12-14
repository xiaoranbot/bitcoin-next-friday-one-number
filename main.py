# One number, one reason: Friday 18 Dec 2026, $49,850.
# Spot was about $47,500 on 14 Dec; Deribit's $1.56B weekly expiry
# settles 08:00 UTC Friday with $51,000 max pain, and the BoJ decision
# that morning (hike to 1.50% expected) caps the pin below max pain.
import os

LINE = (
"BTC $49,850 Friday 18 Dec: $1.56B Deribit options expire 08:00 UTC "
"at $51,000 max pain, pulling spot up; the expected BoJ hike to 1.50% caps the pin."
)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
handle = open(path, "w", encoding="utf-8")
handle.write(LINE + "\n")
handle.close()
print("wrote " + path + " (" + str(len(LINE)) + " chars)")
