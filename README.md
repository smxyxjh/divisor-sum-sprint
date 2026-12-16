# Divisor Sum Sprint: Fastest Python

[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/smxyxjh/divisor-sum-sprint/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/smxyxjh/divisor-sum-sprint/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![make.fun](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

Exact sum of divisors for up to 128 integers below 2^62: small-prime
trial division, deterministic Miller-Rabin for < 2^64, Brent Pollard
rho for hard composites, perfect square/cube shortcuts, result cache.
All public examples pass byte-for-byte (full 128-case practice ~0.05s
locally, cap 1.4s).

## Run

Reads `/input/<id>.in`, writes `/output/<id>.out`; stdin/stdout fallback
for local checks:

```bash
python3 main.py < sample.in
```
