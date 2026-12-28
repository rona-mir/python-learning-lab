# Learning Progress
## 2026-12-26

### Practiced
- Practiced saving AGENTS.md in commits,
- Used `git restore test.py` to discard unstaged changes in `test.py`. 
- creating a branch and working in it.
- pushed the main branch to GitHub and verified that the commit IDs matched.

### Next step
- Python basics

## 2026-12-28 — Quarter 1, Unit 1: Python fundamentals and numerical reasoning

### Concepts and exercises
- Used variables, assignment, `int`, `float`, `str`, and `print()` in VS Code. Ran a battery-count practice script and predicted the effect of changing its value.
- Calculated measured voltage minus target voltage and added a label and units. Observed floating-point rounding in the `11.8 V` versus `12.0 V` case. Tested voltage below, above, and equal to the target using comparisons, Boolean results, and an indented `if`/`else`.
- Reviewed five fictional inventory cases. Corrected the equal-to-minimum decision and explained that zero is a known quantity, while a missing quantity requires investigation. Missing-value handling remains a discussion item.
- Applied the concepts to a shelf with a `25.0 kg` load limit. Ran cases above, at, and below the limit and checked the resulting messages. The voltage and shelf exercises are currently in `voltage_check.py`.

### Evidence and corrections
- Ron typed and ran the code, supplied terminal output, correctly classified `12`, `12.0`, and `"12"`, and explained the inventory distinction between zero and a missing quantity. He used `git status` to identify new files and reported removing the temporary `battery_practice.py` file.
- With guidance, Ron corrected the subtraction order and checked its sign, added separators to `print()` arguments, and fixed a one-line `if`/`else` syntax error by using separate lines and indentation. The shelf exercise required guidance on defining the measured value, completing the calculation, and checking a proposed condition against the requirement.
- Further practice: predict signed differences before running, explain why equality does not trigger a strict comparison, and use a boundary test to catch a reversed condition. Git staging, staged diff review, commit, and push were pending when this entry was written.

### Next exercise
- Build a small inventory shortage check using fictional quantities below, at, and above the minimum. Predict the three results before running and explain what should happen when the quantity is missing.

### Ron's reflection
> learnd how to run code. did basic "if" and "else" equations demonstrated with weight limit on a shelf
