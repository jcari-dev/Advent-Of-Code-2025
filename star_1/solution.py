rotations = []

with open("fun.txt", "r") as file:
    for line in file:
        rotations.append(line.strip())

dial = list(range(100))
dial_length = len(dial)

index = 50
zero_count = 0

for rotation in rotations:

    direction = rotation[0]
    amount = int(rotation[1:])

    if direction == "L":
        step = -1
    elif direction == "R":
        step = 1

    if dial[index] == 0:
        zero_count += 1

    rounds = amount
    while rounds > 0:
        index = (index + step) % dial_length
        rounds -= 1

    print(dial[index])

print(zero_count)
