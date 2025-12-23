import re
from pulp import LpProblem, LpMinimize, LpVariable, lpSum, LpInteger

raw = """
[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}
"""

# ---- PARSE INPUT ----
machines = []
for block in raw.strip().split("\n"):
    # find all button patterns "(a,b,c)"
    buttons = [tuple(map(int, s.split(','))) for s in re.findall(r"\((.*?)\)", block)]
    # find target "{a,b,c,...}"
    target = list(map(int, re.findall(r"\{(.*?)\}", block)[0].split(",")))
    machines.append((buttons, target, block))

# ---- SOLVE EACH MACHINE ----
total_sum = 0
machine_id = 1

for buttons, target, original in machines:
    n_buttons = len(buttons)
    n_counters = len(target)

    # Optimization model
    model = LpProblem("joltage", LpMinimize)
    x = [LpVariable(f"x_{j}", lowBound=0, cat=LpInteger) for j in range(n_buttons)]

    # Each counter must be exactly target[i]
    for i in range(n_counters):
        model += lpSum(x[j] for j in range(n_buttons) if i in buttons[j]) == target[i]

    # Minimize total presses
    model += lpSum(x)

    model.solve()

    # Extract result
    presses = sum(var.value() for var in x)
    total_sum += presses

    print("\n-----------------------------------------")
    print("Original machine input:")
    print(original)
    print("Minimum presses:", presses)

print("\n=========================================")
print("TOTAL MINIMUM PRESSES =", total_sum)
print("=========================================")
