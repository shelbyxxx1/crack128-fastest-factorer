# Crack 128 Big Numbers: Fastest Python Factorer

[![make.fun](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/shelbyxxx1/crack128-fastest-factorer/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/shelbyxxx1/crack128-fastest-factorer/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Factors up to 128 integers below 2^62. Trial division by the primes below
1000, a deterministic Miller-Rabin test for n < 2^64 (fewer bases below the
proven thresholds), square/cube checks, and Pollard's rho with Brent's cycle
search and a gcd every 128 steps for the hard semiprimes. Reads the case from
`/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) and writes `/output/<id>.out`.
