steps = [-1, 0 , 1]

def prepare_map():
    with open("input.txt") as f:
        map = [[j for j in i.strip()] for i in f.readlines()]
    return map

def get_neighbours_count(row, col, map, rows, columns):
    neighbours = 0
    for step in steps:
        new_row = row + step
        for step2 in steps:
            new_col = col + step2
            if step == 0 and step2 == 0:
                continue
            if 0 <= new_row < rows and 0 <= new_col < columns and map[new_row][new_col] == "@":
                neighbours += 1
    return neighbours

# region 1

def first():
    result = 0
    map = prepare_map()

    rows, columns = len(map), len(map[0])

    for row in range(rows):
        for col in range(columns):
            if map[row][col] == "@":
                result += 1 if get_neighbours_count(row, col, map, rows, columns) < 4 else 0

    return result

# endregion 1

# region 2
def find_free(map, rows, columns, result):
    to_clean = []
    for row in range(rows):
        for col in range(columns):
            if map[row][col] == "@":
                if get_neighbours_count(row, col, map, rows, columns) < 4:
                    result += 1
                    to_clean.append([row, col])
    return to_clean, result

def clean(map, to_clean):
    for i in to_clean:
        map[i[0]][i[1]] = "."

def second():
    result = 0
    map = prepare_map()
    rows, columns = len(map), len(map[0])

    while True:
        prev = result
        to_clean, result = find_free(map, rows, columns, result)
        clean(map, to_clean)
        if result == prev:
            break

    return result

# endregion 2

if __name__ == '__main__':
    result = second()
    print(result)