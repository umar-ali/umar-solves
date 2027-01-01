

def solve(p_1, p_2, p_3, t_1, t_2, work_periods):
    idles = []
    for i in range(1, len(work_periods)):
        idles.append(work_periods[i][0] - work_periods[i-1][1])
    idles.append(0)

    tp = 0
    for wp, idle in zip(work_periods, idles):
        if idle > t_1:
            tp += p_1 * ((wp[1] - wp[0]) + t_1)
            idle -= t_1
        else:
            tp += p_1 * ((wp[1] - wp[0]) + idle)
            continue

        if idle > t_2:
            tp += p_2 * t_2
            idle -= t_2
        else:
            tp += p_2 * idle
            continue

        tp += p_3 * idle
    return tp


if __name__ == "__main__":
    n, p_1, p_2, p_3, t_1, t_2 = tuple(map(int, input().split())) 
    work_periods = []
    for _ in range(n):
        work_periods.append(list(map(int,input().split())))
    print(solve(p_1, p_2, p_3, t_1, t_2, work_periods))

