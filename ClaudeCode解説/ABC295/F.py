def total(S, X):  # f(1) + ... + f(X)
    s = int(S)
    count = 0
    for k in range(17):
        right = 10**k
        H = right * 10 ** len(S)
        q, r = divmod(X, H)
        last = min(max(r - s * right + 1, 0), right)
        if S[0] == "0":
            if q == 0:
                continue  # a = 0 しかない
            q -= 1  # a = 0 の分を引く
        count += q * right + last
    return count


for _ in range(int(input())):
    S, L, R = input().split()
    print(total(S, int(R)) - total(S, int(L) - 1))
