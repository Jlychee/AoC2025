from collections import defaultdict

#region 1

def first():
    with open("input.txt") as f:
        map = [i.strip() for i in f.readlines()]
        start = map[0].index('S')

    rays_number = defaultdict(int)
    rays_number[start] = 1
    result = 0

    for i in range(1, len(map)):
        new_rays_number = defaultdict(int)
        for j in rays_number.keys():
            if map[i][j] == "^":
                result += 1
                new_rays_number[j - 1] = 1
                new_rays_number[j + 1] = 1
            else:
                new_rays_number[j] = 1

        rays_number = new_rays_number.copy()
    return result



#endregion 1

#region 2

def go(map, i, j, visited):
    if i == len(map):
        return 1

    if (i, j) in visited:
        return visited[(i, j)]

    if map[i][j] == "^":
        result = go(map, i + 1, j - 1, visited) + go(map, i + 1, j + 1, visited)

    else:
        result = go(map, i + 1, j, visited)

    visited[(i, j)] = result
    return result


def second():
    with open("input.txt") as f:
        map = [i.strip() for i in f.readlines()]

    start = map[0].index('S')
    return go(map, 1, start, {})

#endregion 2

if __name__ == '__main__':
    result = second()
    print(result)