N, M = map(int, input().split())
taro = set()
for _ in range(M):
    a, b = input().split()
    if b == "M" and a not in taro:
        taro.add(a)
        print("Yes")
    else:
        print("No")
