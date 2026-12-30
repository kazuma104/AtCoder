N = input()
K = int(input())

less = [0] * (K + 2)  # less[K+1] は使わない分をためる場所
same = 0
for c in N:
    d = int(c)
    new = [0] * (K + 2)
    for j in range(K + 1):
        new[j] += less[j]
        new[j + 1] += less[j] * 9
    if d > 0:
        if same <= K:
            new[same] += 1  # 0 を選ぶ
            new[same + 1] += d - 1  # 1〜d-1 を選ぶ
        same += 1
    less = new
print(less[K] + (1 if same == K else 0))
