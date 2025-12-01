# Parse input
puzzle_input = []
with open("./input", "r") as file:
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
