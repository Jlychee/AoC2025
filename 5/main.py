def prepare_ranges(r):
    data = [[r[0][0], r[0][1]]]
    for i in range(1, len(r)):
        prev_start = data[-1][0]
        prev_end = data[-1][1]
        curr_start = r[i][0]
        curr_end = r[i][1]

        if prev_start <= curr_start <= prev_end:
            data[-1][0] = prev_start
            data[-1][1] = max(curr_end, prev_end)
        else:
            data.append([curr_start, curr_end])
    return data


# region 1

def read_data_first():
    r = []
    available = []
    is_available = False
    with open("input.txt") as f:
        for line in f.readlines():
            if line == '\n':
                is_available = True
                continue
            if not is_available:
                r.append(list(map(int, line.strip().split('-'))))
            else:
                available.append(int(line.strip()))
    return r, available


def first():
    r, available = read_data_first()
    r = sorted(r, key=lambda x: (x[0], x[1]))
    data = prepare_ranges(r)
    result = 0

    for i in available:
        for range in data:
            if range[0] <= i <= range[1]:
                result += 1
                break
    return result


# endregion 1

# region 2

def read_data_second():
    r = []
    with open("input.txt") as f:
        for line in f.readlines():
            if line == '\n':
                break
            r.append(list(map(int, line.strip().split('-'))))
    return r


def second():
    r = read_data_second()
    r = sorted(r, key=lambda x: (x[0], x[1]))
    data = prepare_ranges(r)
    return sum(i[1] - i[0] + 1 for i in data)



# endregion 2

if __name__ == '__main__':
    result = second()
    print(result)
