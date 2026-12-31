c = [list(map(int, input().split())) for _ in range(3)]

b = c[0]  # a_1 = 0 と決める
a = [c[i][0] - b[0] for i in range(3)]
ok = all(c[i][j] == a[i] + b[j] for i in range(3) for j in range(3))
print("Yes" if ok else "No")
