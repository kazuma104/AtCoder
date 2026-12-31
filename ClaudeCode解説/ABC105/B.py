N = int(input())
ok = any(4 * a + 7 * b == N for a in range(26) for b in range(15))
print("Yes" if ok else "No")
