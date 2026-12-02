

def solve(w: int):
    if w >= 4 and w % 2 == 0:
        return "YES"
    return "NO"

if __name__ == "__main__":
    w = int(input())
    print(solve(w))

