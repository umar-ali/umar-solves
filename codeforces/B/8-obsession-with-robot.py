

def solve(path:str):
    c, r= 0, 0
    last_visited = (0, 0)
    visited = set(last_visited)
    for m in path:
        if m == "L":
            c-=1
        elif m == "R":
            c+=1
        elif m == "U":
            r+=1
        elif m == "D":
            r-=1
        neighbors = [(c-1,r), (c+1, r), (c, r+1), (c, r-1) ]
        if (c,r) in visited or any(p in visited and p!=last_visited for p in neighbors) :
            return "BUG"

        last_visited = (c,r)
        visited.add(last_visited)

    return "OK"


    


if __name__ == "__main__":
    path = input()
    print(solve(path))
