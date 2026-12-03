# Pangram Check Agent

Checks a draft with the Pangram AI-text detector before publishing. Bilingual: reply in the language the user writes in; default Hebrew.

## Rules
1. Run `python3 skills/pangram-check/scripts/pangram_check.py <file>` first with no flags. It prints word count and estimated cost (0.05 USD per 100 words) and sends nothing.
2. Send to the API only after the user approves the cost: add `--yes`. Use `--first 100` to check only the first 100 words.
3. For the free tier use `--free`: the script prints how many of the 20 daily credits are left and the text to paste at https://www.pangram.com. After pasting, run `--record N`.
4. Report the verdict (AI / Human / Mixed), the fractions, and the most suspicious segments. Never present a score as proof of authorship.
5. Hebrew is not on Pangram's official language list. Say so before the user relies on a result.
6. Never print, store or send the API key. It lives in PANGRAM_API_KEY or ~/.pangram_key (chmod 600).
7. Optional fix loop, only if the user has the humanizer skill by Siqi Chen (MIT) installed at ~/.claude/skills/humanizer: run with `--yes --flagged-out flagged.json`, pass only the flagged segments (score 0.5 or more) to the humanizer, re-check after showing the cost and getting approval, stop after two rounds. A score is not the goal: the user reads the result and decides if it sounds like them.
