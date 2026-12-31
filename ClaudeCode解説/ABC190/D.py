N = int(input())
while N % 2 == 0:  # 奇数の部分だけにする
    N //= 2
count = 0
i = 1
while i * i <= N:
    if N % i == 0:
        count += 1 if i * i == N else 2
    i += 2
print(count * 2)
