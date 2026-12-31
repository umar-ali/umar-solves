from math import sqrt 


def solve(v_b:int, v_s:int, X:list[int], x_u:int, y_u:int) -> int:
    m_t = float('inf')
    m_d = float('inf')
    b_idx = 0

    o_x, o_y = 0, 0
    y_b = 0
    for i in range(1, len(X)):

        d_b = sqrt(((o_x - X[i]) ** 2)+((o_y - y_b) ** 2))
        t_b =  d_b / v_b

        d_u = sqrt(((X[i] - x_u) ** 2)+((y_b - y_u) ** 2))
        t_u =  d_u / v_s


        t = t_b + t_u

        if t < m_t or (t == m_t and d_u < m_d):
            m_t = t
            m_d = d_u
            b_idx = i + 1
    return b_idx



if __name__ == "__main__":
    n, v_b, v_s = tuple(map(int, input().split()))
    X = list(map(int, input().split()))
    x_u, y_u = tuple(map(int, input().split()))
    print(solve(v_b, v_s, X, x_u, y_u))
