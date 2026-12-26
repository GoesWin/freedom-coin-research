"""Freedom Coin v0.3 | Reproduce pages 5–9 with Python 3.9+.
Run python reproduce.py. Standard library only. All units are hypothetical.
"""
from fractions import Fraction as F
from math import sqrt
from collections import defaultdict

def risk(q, balance, cost, rounds=100):
    """Probability of failing to fund all rounds. Enter pool share q as a fraction."""
    q, balance, cost = map(lambda x: F(str(x)), (q, balance, cost))
    if not F(1,100) <= q <= 1 or cost < 0 or balance < 0 or rounds < 1:
        raise ValueError("Check pool share, cost, balance and number of rounds.")
    # After t rounds the balance depends only on the win count k.
    active = {0:F(1)}
    failed = F(0)
    for t in range(rounds):
        next_state = defaultdict(F)
        for k,p in active.items():
            if balance + k/q - t*cost < cost:
                failed += p
            else:
                if q < 1:
                    next_state[k] += p*(1-q)
                next_state[k+1] += p*q
        active = next_state
        assert failed + sum(active.values()) == 1
    return failed

if __name__ == '__main__':
    print('Page 5 | A B C D, D aggregated')
    for weights in ([1,9,30,60], [1,3,sqrt(30),sqrt(60)], [1,3,sqrt(30),60]):
        print([round(w*1000/sum(weights),1) for w in weights])
    print('Page 6 | No payout in 100 and 300 solo blocks, then in 100 blocks with a 10% pool')
    print(.99**100, .99**300, .9**100)
    print('Standard deviation of solo receipts over 100 blocks', 100*sqrt(100*.01*.99))
    print('Page 7–8 | Pool share (%), failure risk (%) for balance 10 at costs 0.8, 1, 1.2 and balance 25 at cost 0.8')
    for percent in (1,5,10,25,100):
        print(percent, *[round(100*float(risk(F(percent,100),b,c)),1)
                         for b,c in ((10,.8),(10,1),(10,1.2),(25,.8))])
    assert risk(.01,10,.8) == F(99,100)**12
    assert risk(1,10,1.2) == 1 and risk(1,25,1.2) == 0
    print('Page 9 | Year, miners, annual units per miner, original cohort shares of coins and participants (%)')
    original = F(0)
    for t in range(1,101):
        n = 100 + 10*(t-1)
        original += F(100,n)
        if t in (1,10,25,50,100):
            print(t,n,round(1_000_000/n),round(float(100*original/t),1),round(10000/n,1))
