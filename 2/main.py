# region 1

def first():
    with open("input.txt") as f:
        line = f.readline().split(',')
        ranges = [list(map(int, i.split('-'))) for i in line if i != '\n']
        ids = []
        result = []

        for r in ranges:
            ids.extend(list(range(r[0], r[1] + 1)))

        for id in ids:
            id = str(id)
            if id.startswith('0') or id[:len(id) // 2] == id[len(id) // 2:]:
                result.append(id)

        return [int(i) for i in result]


# endregion 1


# region 2

def is_invalid(id):
    current = ''
    for i in id:
        current += i
        block_count = (len(id) / len(current))
        if len(current) != len(id) and block_count % 1 == 0 and id == id[:len(current)] * int(block_count):
            return True
    return False


def second():
    with open("input.txt") as f:
        line = f.readline().split(',')
        ranges = [list(map(int, i.split('-'))) for i in line if i != '\n']
        ids = []
        result = []

        for r in ranges:
            ids.extend(list(range(r[0], r[1] + 1)))

        for id in ids:
            id = str(id)
            if is_invalid(id):
                result.append(id)


        return [int(i) for i in result]

# endregion 2

if __name__ == '__main__':
    result = second()
    print(result)
    print(sum(result))