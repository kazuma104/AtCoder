N = int(input())
H = list(map(int, input().split()))

before = 0
ok = True
for h in H:
    if h > before:
        before = h - 1  # 1 低くする
    elif h < before:
        ok = False
        break
print("Yes" if ok else "No")
