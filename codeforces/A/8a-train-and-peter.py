
def check_substr(S, w1, w2):

    #check forward
    i = 0

    j = 0
    while i < len(S) and j < len(w1):
        if w1[j] == S[i]:
            i += 1
            j += 1
        else:
            i += 1
    k = 0
    while j == len(w1) and i < len(S) and k < len(w2):
        if w2[k] == S[i]:
            i += 1
            k += 1
        else:
            i += 1
    if j == len(w1) and k == len(w2):
        return True
    return False

def solve(S, w1, w2):
    forward =  check_substr(S, w1, w2)
    backward =  check_substr(S[::-1], w1, w2)
    if forward and backward:
        return "both"
    elif forward:
        return "forward"
    elif backward:
        return "backward"
    else:
        return "fantasy"




if __name__ == "__main__":
    S = input()
    w1 = input()
    w2 = input()
    print(solve(S, w1, w2))
