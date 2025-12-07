# region 1

def first():
    current = 50
    mod = 100
    count = 0

    with open("input.txt") as f:
        lines = f.readlines()
        for line in lines:
            line = line.strip("\n")
            if line.startswith("L"):
                current = (current - int(line[1:]))
            else:
                current = (current + int(line[1:]))

            current %= mod
            count += 1 if current == 0 else 0
    return count

# endregion 1

# region 2

def second():
    current = 50
    mod = 100
    count = 0

    with open("input.txt") as f:
        lines = f.readlines()
        for line in lines:
            line = line.strip("\n")
            delta = int(line[1:])

            count += (delta // mod)
            remainder = delta % mod
            if line.startswith("L"):
                if current != 0 and remainder >= current:
                    count += 1
                current = (current - delta) % mod

            else:
                if current != 0 and remainder + current >= mod:
                    count += 1
                current = (current + delta) % mod

    return count

# endregion 2

if __name__ == "__main__":
    result = second()
    print(result)