N = int(input())
a = list(map(int, input().split()))

odd = sum(1 for x in a if x % 2 == 1)
four = sum(1 for x in a if x % 4 == 0)
two = N - odd - four

if two == 0:
    ok = odd <= four + 1
else:
    ok = odd <= four
print("Yes" if ok else "No")
