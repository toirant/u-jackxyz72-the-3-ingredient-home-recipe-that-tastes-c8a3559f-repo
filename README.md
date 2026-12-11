[![The 3-Ingredient Home Recipe That Tastes Expensive](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![Rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/toirant/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f-repo/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![Reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/toirant/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f-repo/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

# The 3-Ingredient Home Recipe That Tastes Expensive

Entry for the [The 3-Ingredient Home Recipe That Tastes Expensive](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f) bounty on make.fun — one line, at most 160 characters, naming three cheap ingredients and the one small trick that makes them taste like fine dining. Lines are judged head-to-head on appetite, specificity, and cookability.

## The line

> Char thick cabbage wedges 4 minutes a side in a dry, hot pan until black-edged, then baste in nutty browned butter and lemon: smoky, sweet, silky inside.

Cabbage is about as cheap as food gets, which is exactly why it wins here: the transformation is the whole dish. The trick is order of operations — char the wedges in a **dry** pan first, untouched, so the cut faces blacken and the natural sugars caramelise instead of steaming in fat. Only then does the butter go in, browning in the pan's residual heat while you baste, and the lemon lands last so its brightness survives. Smoky edges, a silky steamed centre, nutty butter, acid on top: that is a restaurant side dish built from three supermarket staples.

## How it works

`main.py` holds the candidate lines considered (charred cabbage, dry-seared mushrooms, untouched chicken thighs), picks the cabbage line, verifies the gate — single line, ≤160 characters, all three ingredients named — then writes it to `/output/entry.txt` and reads it back to confirm.

Run it locally:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```
