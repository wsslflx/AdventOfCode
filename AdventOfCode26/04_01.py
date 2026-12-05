# 6 colors possible + ?
with open("input04.txt") as f:
    input = [list(line.rstrip("\n")) for line in f if line.strip()]


with open("test_grid") as f:
    test = [list(line.rstrip("\n")) for line in f if line.strip()]
#print(test)

"""
instructions = []
for y in range(len(input)):
    unique = set(y)
    if len(unique) == 1:
        if input[y][0] == "?":
            instructions.append("r")
        else:
            instructions.append("input[y][0]")
    elif len(unique) == 2:
        if "?" in unique:
            rest = (unique - {"?"}).pop()
            instructions.append(rest)
"""

def smallest_period(s):
    n, pi = len(s), [0] * len(s)
    for i in range(1, n):
        k = pi[i-1]
        while k != 0 and s[i] != s[k]:
            k = pi[k-1]
        if s[i] == s[k]:
            k += 1
        pi[i] = k
    p = n - pi[-1]
    return s[:p]

def smallest_strong_period(s):
    n = len(s)
    for p in range(1, n + 1):
        block = ["?"] * p
        ok = True
        for i, ch in enumerate(s):
            if ch == "?":
                continue
            slot = i % p
            if block[slot] == "?":
                block[slot] = ch
            elif block[slot] != ch:
                ok = False
                break
        if ok:
            return block




def first_star(input):
    count = 0
    instructions = []
    for y in range(len(input)):
        starting_question_count = 0
        while input[y] and input[y][0] == "?":
            input[y].pop(0)
            starting_question_count += 1
        while input[y] and input[y][len(input[y])-1] == "?":
            input[y].pop(len(input[y])-1)
        if input[y]:
            period = smallest_strong_period(input[y])
            unique = set(period)
            if (len(unique)) == 1:
                if "?" in unique:
                    period = ["r"]
                else:
                    period = [unique]
            elif (len(unique)) == 2:
                if "?" in unique:
                    rest = (unique - {"?"}).pop()
                    period = [rest]
            else:
                if "?" in period:
                    period = ["r" if c == "?" else c for c in period]

        else:
            period = ["r"]
        while starting_question_count > 0:
            period.insert(0, period.pop())
            starting_question_count -= 1
        count += len(period)
        instructions.append(period)

    return count

def second_star(input):
    starting_question_count = 0
    flat = [c for row in input for c in row]
    while flat and flat[0] == "?":
        flat.pop(0)
        starting_question_count += 1
    while flat and flat[len(flat) - 1] == "?":
        flat.pop(len(flat) - 1)
    period = smallest_strong_period(flat)
    while starting_question_count > 0:
        period.insert(0, period.pop())
        starting_question_count -= 1
    return period

period = second_star(input)
print(len(period))