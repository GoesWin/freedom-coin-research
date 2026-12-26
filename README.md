# Freedom Coin • Who can afford to wait for a payout?

**[Download the English paper (PDF, 13 pages)](https://raw.githubusercontent.com/GoesWin/freedom-coin-research/main/Freedom_Coin_v0.3_EN.pdf)** · [Preview on GitHub](Freedom_Coin_v0.3_EN.pdf) · [Inspect the calculations](reproduce.py) · [See the reference output](results.txt)

**Disclosure.** I connected ideas and asked questions. ChatGPT wrote the full paper and code, searched the literature and ran the calculations. I have yet to verify every result independently. I will weigh feedback and use AI to help understand criticism and draft replies. I take responsibility for the responses I share.

This independent thought experiment is unrelated to FREED. It has no token, live network, sale or fundraising campaign. Version 0.3 is open for criticism and has not been peer reviewed.

## The question

Two miners have equal expected gross receipts per round. Can one be forced to quit sooner because of when the money arrives?

With 10 units of starting funds, a cost of 0.8 per round and 1% of computing power, the modeled probability of being unable to fund all 100 rounds is 88.6% alone and 52.3% in a pool with 10% of network power. Payments settle immediately. Costs, prices and computing power are fixed. No borrowing or pool fees are allowed. These are illustrative calculations, not measured dropout rates.

## Reproduce the paper

Use Python 3.9 or newer with its standard library. From this folder run the following command.

```sh
python reproduce.py
```

On Windows, try `py reproduce.py`. The script runs offline, needs no account or wallet and does no mining. Compare its output with [results.txt](results.txt). It covers identity splitting (p. 5), payment timing (p. 6), the funding model (pp. 7–8) and entry cohorts (p. 9).

To model a different pool, run this example in Python from the same folder.

```python
from reproduce import risk
print(float(risk(0.10, 25, 0.8, 100)))  # pool share, starting funds, cost, rounds
```

A miner pays before each round. A balance exactly equal to the cost is sufficient. A participant who pays for round 100 succeeds even if they cannot pay for round 101. The model assumes a constant individual share of 1%. Pool shares include that miner.

## Challenge the argument

What changes if rewards cannot be spent for five rounds? Who bears the cost of an advance? Could a rule that helps small miners hurt users with even less money?

For a calculation issue, give the page, assumptions, expected result and steps to reproduce. For a conceptual objection, suggest a counterexample or a different measure of fairness. Please keep personal data, wallet information and promotions out of submissions.
