"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Structure:
- Open on the lived detail: the loss screenshot still open / refreshing.
- Confess my own first loss so it never reads as a lecture.
- One honest lesson only: if I cannot explain the buy in one calm
  sentence, I am chasing a mood, not investing.
- Encouragement without flattery: tuition paid early; friend intact.
- Close on one concrete image to hold: tea on Sunday, writing that
  one sentence together.
Key lines drafted: "staring won't refund you"; "the chart owed me an
apology"; "you paid tuition early, and cheaper than most".
"""

import os

TEXT = """Hey,

I know that screenshot is still open on your phone. Close it. Not because it doesn't hurt, but because staring won't refund you.

My first loss, I kept refreshing like the chart owed me an apology. It didn't. What I'd really bought wasn't a coin; it was the feeling of not being left out. So here's the one lesson I keep: if I can't explain why I'm buying in one calm sentence, I'm not investing, I'm chasing a mood.

You paid tuition early, and cheaper than most. You're still exactly who you were before that red candle: curious, capable, my friend.

Come over Sunday. I'll make tea. We'll laugh badly, then write your one sentence together, before either of us buys anything again.

— Me"""

assert 1 <= len(TEXT) <= 700, len(TEXT)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT if TEXT.endswith("\n") else TEXT + "\n")
