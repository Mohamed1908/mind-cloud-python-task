K, M = map(int, input().split())
lists = []
for _ in range(K):
    elements = list(map(int, input().split()))
    numbers = elements[1:]
    squared_mod = [x * x % M for x in numbers]
    lists.append(squared_mod)

dp = {0}  # Initialize with sum 0 (0 lists)
for lst in lists:
    new_dp = set()
    for r in dp:
        for num in lst:
            new_r = (r + num) % M
            new_dp.add(new_r)
    dp = new_dp

print(max(dp))