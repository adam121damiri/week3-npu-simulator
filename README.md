# Mini NPU Simulator — Classifying 3×3 Patterns (X, +) with MAC

`npu_sim.py` reads a 3×3 array of 0s and 1s and uses MAC (multiply–accumulate)
operations to decide whether it is an X shape or a + shape.
Only the Python standard library (json, os) is used.

## How to Run

Requires Python 3.10 or later.

```
python npu_sim.py
```

- `1` — enter a 3×3 array, see the MAC scores and result, optionally save it to data.json
- `2` — analyze every array in data.json and save the results to result.json
- `0` — exit

## Sample Run

```
Select: 2
[Analyze data.json] 8 arrays
p1: X (X=5, +=1)
p2: + (X=1, +=5)
p3: X (X=4, +=1)
p4: + (X=2, +=5)
p5: UNKNOWN (X=5, +=5)
p6: INVALID (Not a 3x3 array)
my_x: X (X=5, +=1)
my_plus_플러스: + (X=1, +=5)
Results saved to result.json.
```

## Why All 1s Gives UNKNOWN

When all 9 cells are 1, every filled cell of the X template matches the input,
so the X score is 5. The + template also has 5 filled cells, so the + score
is also 5. Because the two scores are equal, classify() returns UNKNOWN: the
templates only reward filled cells and never penalize the input for cells that
should be empty, so a fully filled grid looks equally like both shapes.