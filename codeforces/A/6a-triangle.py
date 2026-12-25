

def solve(sides):
    sides.sort()

    if (sides[0] + sides[1]) > sides[2]  or (sides[1] + sides[2]) > sides[3]:
        return "TRIANGLE"
    elif (sides[0] + sides[1]) == sides[2]  or (sides[1] + sides[2]) == sides[3]:
        return "SEGMENT"
    return "IMPOSSIBLE"


if __name__ == "__main__":
    sides = list(map(int, input().split(' ')))
    print(solve(sides))

