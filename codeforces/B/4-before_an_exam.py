YES = "YES"
NO = "NO"


def solve(d: int, sum_time: int, time_ranges: list[tuple[int]]):
    min_rng = [r[0] for r in time_ranges]
    max_rng = [r[1] for r in time_ranges]

    if sum_time < sum(min_rng) or sum_time > sum(max_rng):
        print(NO)
    else:
        bal_study = sum_time - sum(min_rng)
        study_time = min_rng
        ptr = 0
        while bal_study > 0 and ptr < len(time_ranges):
            cap = (max_rng[ptr] - min_rng[ptr])
            extra = min(cap, bal_study)
            study_time[ptr] += extra
            bal_study -= extra
            ptr+=1
        print(YES)
        print(*study_time, end="\n")


if __name__ == "__main__":
    d, sum_time = tuple(map(int, input().split()))
    time_ranges = [tuple(map(int, input().split())) for _ in range(d)]
    solve(d, sum_time, time_ranges)
