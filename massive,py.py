#1-misol
import sys
def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    k = int(data[1])
    MOD = 10**9 + 7
    dp = [0] * (k + 1)
    dp[0] = 1
    for i in range(1, n + 1):
        new_dp = [0] * (k + 1)
        current_sum = 0
        for j in range(k + 1):
            current_sum = (current_sum + dp[j]) % MOD
            if j >= i:
                current_sum = (current_sum - dp[j - i] + MOD) % MOD
            new_dp[j] = current_sum
        dp = new_dp
    print(dp[k])
if __name__ == '__main__':
    solve()
#2-misol
import sys
def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    m = int(data[1])
    a = [0] + [int(x) for x in data[2:n+2]]
    intervals = []
    idx = n + 2
    for _ in range(m):
        l = int(data[idx])
        r = int(data[idx+1])
        intervals.append((l, r))
        idx += 2
    intervals.sort(key=lambda x: x[1])
    chosen_points = set()
    chosen_points.add(1)
    last_r = -1
    for l, r in intervals:
        if l == 1:
            continue
        has_point = False
        for p in chosen_points:
            if l <= p <= r:
                has_point = True
                break
        if not has_point:
            best_p = r
            best_val = a[r]
            chosen_points.add(best_p)
    if 1 not in chosen_points:
        chosen_points.add(1)
    way = sorted(list(chosen_points))
    unique_vals = set(a[p] for p in way)
    print(f"{len(unique_vals)} {len(way)}")
    print(*(way))
if __name__ == '__main__':
    solve()    
    