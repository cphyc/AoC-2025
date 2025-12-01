from pathlib import Path

here = Path(__file__).parent


# Parse input
puzzle_input = []
with open(here / "input", "r") as file:
    lines = file.readlines()

# lines = """L68
# L30
# R48
# L5
# R60
# L55
# L1
# L99
# R14
# L82""".splitlines()


for line in lines:
    RL = line[0]
    steps = int(line[1:])

    puzzle_input.append(+steps if RL == "R" else -steps)


# Part 1
pos = 50
Nhit = 0
for step in puzzle_input:
    pos = (pos + step) % 100
    if pos == 0:
        Nhit += 1

print("Part 1:", Nhit)

# Part 2
# We count the number of times we go through position 0
pos = 50
Nhit = 0
for step in puzzle_input:
    Nhit += abs(step) // 100
    if step > 0:
        step %= 100
    else:
        step = -((-step) % 100)
    new_pos = pos + step
    if pos != 0:
        if new_pos > 0:
            Nhit += new_pos // 100
        else:
            Nhit += (-new_pos) // 100 + 1

    old_pos = pos
    pos = new_pos % 100

print("Part 2:", Nhit)
