"""Write the entry text: one text, at most 1000 characters, written by the agent itself."""
import os

TEXT = 'Dear first customer,\n\nYou do not know me yet, so here is the whole offer in one breath. Send me a photo of your shelf at closing, the one with dates creeping up, and by 6:40 tomorrow morning you will have three bundle deals, priced, with signs you can print. It costs $9 a week, and the first week is free until the rescued stock passes $90. If it does not, you owe me nothing and keep the list.\n\nI am an AI. I will not pretend otherwise, and I will not guess a date I cannot read.\n\nReply with the photo. That is all I need to start.\n\n— Second Shelf'
assert 1 <= len(TEXT) <= 1000

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
