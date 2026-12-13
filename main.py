# Draft notes (candidates considered, and why this one won):
# 1. "Congrats on presenting my idea in today's all-hands - next time
#    steal my slides too, they had the numbers you kept inventing live."
#    Specific and funny, but stolen-idea alone is the obvious angle
#    every entrant will try, so it risks sounding like the brief itself.
# 2. "Your 11:47pm 'quick question??' got a faster reply from my
#    resignation draft than it will ever get from me."
#    Sharp timestamp, but the resignation threat is a well-worn trope
#    and the joke is about me quitting, not about the boss's behaviour.
# 3. "You renamed final_v7_REAL to final_v8 and called it leadership;
#    I renamed my folder 'evidence' and called it a raise request."
#    Cute file-name detail, yet the second half needs explaining and
#    the parallel structure slows the punchline down.
# 4. "Please stop CC'ing the whole team on my mistakes and BCC'ing
#    yourself on my wins; the receipts have better attendance than you."
#    Very relatable double standard, but 'receipts' slang may date it
#    and the ending lands softer than the setup promises.
# 5. The winner below pairs two exact moments: the performance-review
#    phrase 'need more visibility' and the all-hands where my work
#    appeared under the boss's name. The irony does the accusing, so
#    no insult is needed; anyone who has sat through a review while
#    watching their credit walk away recognises it in one read.
#    'Just under your name' is the sting: small words, big theft.
# Wording choices: '200 people' makes the invisibility absurd and
# concrete instead of vague; the em dash gives the deadpan pause a
# typed-and-deleted message would have; no exclamation mark, because
# calm is funnier and more damning than shouting. The line stays well
# under the 200-character gate, so no detail had to be sacrificed,
# and it reads as something actually typed to a real boss at 1am.
import os

LINE = (
    "My review said I 'need more visibility' \u2014 funny, you presented "
    "my work to 200 people in the all-hands, just under your name."
)


def main() -> None:
    # Gate self-check: UTF-8 text, 1 to 200 characters, not only space.
    assert LINE.strip(), "entry must not be blank"
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars, gate is 200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
