# dicestats-cli

Roll dice from the command line and see the totals as an ASCII histogram. The
roller accepts standard `NdM` expressions, takes an optional seed so runs are
repeatable, and can print raw tallies as JSON for scripting.

```
python -m dicestats 3d6 --rolls 1000 --seed 7
```

Output starts with the normalized expression and the seed, then one row per
possible total, including totals that never came up:

```
3d6 x1000 seed=7
  3 | ######## 1
  4 | ########## 3
  ...
```

Use `--json` for a machine readable summary, or `--rolls` to change how many
times the dice are thrown. Invalid expressions and non-positive roll counts
exit with status 2.

Requires Python 3.10+ and nothing outside the standard library. Run the tests
with `python -m unittest discover -s tests`.

Clone it with `git clone https://github.com/ladageneralova/dicestats-cli`.
