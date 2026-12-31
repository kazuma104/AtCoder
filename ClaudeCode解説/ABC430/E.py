import sys


def main():
    data = sys.stdin.buffer.read().split()
    out = []
    for t in range(int(data[0])):
        A, B = data[1 + 2 * t], data[2 + 2 * t]
        n = len(A)
        # back[i] = B の最初の i 文字の、前と後ろが同じ部分の最大の長さ
        back = [0] * (n + 1)
        back[0] = -1
        j = -1
        for i in range(n):
            while j >= 0 and B[i] != B[j]:
                j = back[j]
            j += 1
            back[i + 1] = j
        ans = -1
        j = 0
        for i in range(2 * n - 1):
            c = A[i] if i < n else A[i - n]
            while j >= 0 and c != B[j]:
                j = back[j]
            j += 1
            if j == n:
                ans = i - n + 1
                break
        out.append(ans)
    print("\n".join(map(str, out)))


main()
