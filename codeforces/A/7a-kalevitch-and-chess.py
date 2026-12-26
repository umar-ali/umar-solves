


N = 8 # 8x8 matrices

def solve(B:list[list[int]]) -> int:
    #check first row an first column

    r_1 = set(i for i in range(N) if B[0][i] == 'B')
    c_1 = set(i for i in range(N) if B[i][0] == 'B')

    
    r_cnt = len(c_1)
    c_cnt = len(r_1)


    #check each collecte row
    for i in c_1:
        for j in range(N):
            if B[i][j] != 'B':
                r_cnt -= 1
                if j in r_1:
                    r_1.remove(j)
                    c_cnt -= 1
                break
    
    #check each collected column 
    for i in r_1:
        for j in range(N):
            if B[j][i] != 'B':
                c_cnt -= 1
                break

    return min(r_cnt + c_cnt, N)

if __name__ == "__main__":
    B = []
    for i in range(N):
        r = input().strip()
        B.append(r)
    #B= r.split(" ")
    print(solve(B))

            
