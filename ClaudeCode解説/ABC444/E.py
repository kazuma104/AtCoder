import sys


def main():
    N, D, *A = map(int, sys.stdin.buffer.read().split())
    box = {}  # 箱の番号 -> その中の数
    left = 0
    ans = 0
    for right in range(N):
        a = A[right]
        k = a // D
        for i in (k - 1, k, k + 1):
            if i in box and abs(box[i] - a) < D:
                x = box[i]
                while True:  # x が出るまで、左はしを進める
                    y = A[left]
                    left += 1
                    del box[y // D]
                    if y == x:
                        break
        box[k] = a
        ans += right - left + 1
    print(ans)


main()
