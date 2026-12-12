[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/sarivenia84-netizen/tiny-lis-1212/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/sarivenia84-netizen/tiny-lis-1212/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

# Tiny LIS — Shortest Python Subsequence Solver

`main.py` reads `/input/<id>.in` and writes one decimal integer per test case
to `/output/<id>.out`: the length of the longest strictly increasing
subsequence of that case's numbers.

Design:
- O(N log N) patience method: the tail list `t` keeps, for each subsequence
  length, the smallest possible last value; `bisect_left` places every number,
  so equal values replace in place and never extend the sequence (strictness);
- the whole file is parsed in one C-level `bytes.split()` and consumed through
  a `map(int, ...)` iterator — no per-number index arithmetic;
- answers are collected in a list and joined once, one write per test file;
- stdlib only (`bisect`, `os`), sized for the smallest-code objective.
