def main():
    S = input()
    R = S[::-1]
    T = R + "#" + S
    # same[i] = T の先頭 i+1 文字の、先頭と後ろが一致する最大の長さ
    same = [0] * len(T)
    k = 0
    for i in range(1, len(T)):
        c = T[i]
        while k and T[k] != c:
            k = same[k - 1]
        if T[k] == c:
            k += 1
        same[i] = k
    print(S + R[len(R) - (len(S) - k):] if k < len(S) else S)


main()
