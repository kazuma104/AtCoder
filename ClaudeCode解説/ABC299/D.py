N = int(input())
l, r = 1, N
while r - l > 1:
    m = (l + r) // 2
    print("?", m, flush=True)
    if input().strip() == "0":
        l = m
    else:
        r = m
print("!", l, flush=True)
