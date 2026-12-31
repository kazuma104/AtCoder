def main():
    N = int(input())
    E, T, F = [""] * (N + 1), [""] * (N + 1), [""] * (N + 1)
    e, t = [0] * (N + 1), [0] * (N + 1)  # 長さ
    for n in range(1, N + 1):
        if n in (1, 11, 111, 1111):
            E[n] = T[n] = F[n] = str(n)
        else:
            product = None
            for a in range(2, n):
                if n % a == 0:
                    b = n // a
                    if product is None or t[a] + len(F[b]) + 1 < len(product):
                        product = T[a] + "*" + F[b]
            best, k = 10**9, 0
            for a in range(1, n):
                x = e[a] + t[n - a]
                if x < best:
                    best, k = x, a
            E[n] = E[k] + "+" + T[n - k]
            if product is not None and len(product) < len(E[n]):
                E[n] = product
            F[n] = "(" + E[n] + ")"
            T[n] = F[n]
            if product is not None and len(product) <= len(F[n]):
                T[n] = product
        e[n], t[n] = len(E[n]), len(T[n])
    print(E[N])


main()
