from math import gcd
D = 6 # 6 sides
def solve(Y, W):
    m = D - max(Y, W) + 1
    g = gcd(m, D)
    return f"{m//g}/{D//g}" 

if __name__ == "__main__":
    Y, W = tuple(map(int, input().split(" ")))
    print(solve(Y, W))

