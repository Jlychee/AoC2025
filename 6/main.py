# region 1

def first():
    result = 0

    numbers_lines = []
    with open("input.txt") as f:
        for line in f:
            numbers_lines.append(line.strip().split())
    operators = numbers_lines[-1]
    numbers_lines.pop(-1)

    for i in range(len(operators)):
        line = [j[i] for j in numbers_lines]
        result += eval(operators[i].join(line))

    return result


# endregion 1

# region 2

def second():
    result = 0
    numbers_lines = []

    with open("input.txt") as f:
        for line in f:
            numbers_lines.append(line.rstrip("\n"))

    operators = numbers_lines[-1].split()
    numbers_lines.pop(-1)
    max_ln = max([len(i) for i in numbers_lines])
    numbers_lines = [i.ljust(max_ln, ' ') for i in numbers_lines]

    ind = 0
    current_col = []
    for i in range(len(numbers_lines[0])):
        line = [j[i] for j in numbers_lines if j[i] != ' ']
        if "".join(line) == "":
            result += eval(operators[ind].join(current_col))
            current_col = []
            ind += 1
            continue
        current_col.append("".join(line))
    result += eval(operators[ind].join(current_col))
    return result

# endregion 2

if __name__ == "__main__":
    result = second()
    print(result)
