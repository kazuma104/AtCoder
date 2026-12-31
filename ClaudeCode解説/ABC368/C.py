N = int(input())
T = 0
for h in map(int, input().split()):
    T += h // 5 * 3
    h %= 5
    while h > 0:
        T += 1
        h -= 3 if T % 3 == 0 else 1
print(T)
