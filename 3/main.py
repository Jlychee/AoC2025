# region 1
from inspect import stack


def first():
    with open("input.txt") as f:
        lines = [line.strip() for line in f.readlines()]
        max_in_line = {}
        ind = 0

        for line in lines:
            max_in_line[ind] = int(line[:2])
            for c in line[2:]:
                current_mx = max_in_line[ind]
                mx = max(current_mx, current_mx // 10 * 10 + int(c), current_mx % 10 * 10 + int(c))
                max_in_line[ind] = mx
            ind += 1

    return sum([i for i in max_in_line.values()])

# endregion 1

# region 2

def second():
    with open("input.txt") as f:
        lines = [line.strip() for line in f.readlines()]
        n = len(lines[0])
        max_in_line = {}
        ind = 0

        for line in lines:
            to_remove = n - 12
            stack = []
            for c in line:
                if stack:
                    while stack and int(c) > stack[-1] and to_remove:
                        stack.pop(-1)
                        to_remove -= 1
                stack.append(int(c))
            if len(stack) > 12:
                stack = stack[:12]
            max_in_line[ind] = int(''.join(map(str, stack)))
            ind += 1

    print(max_in_line)
    return sum([i for i in max_in_line.values()])

# endregion 2

if __name__ == '__main__':
    result = second()
    print(result)