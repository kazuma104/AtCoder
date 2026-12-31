N = int(input())
p = list(map(int, input().split()))

count = 0
i = 0
while i < N:
    if p[i] == i + 1:
        count += 1
        i += 2  # 右隣もまとめて直る
    else:
        i += 1
print(count)
