N, M = map(int, input().split())


def nested(left, right):
    # 外側から順に組を作る
    while left < right:
        print(left, right)
        left += 1
        right -= 1


nested(1, M + 1)
nested(M + 2, 2 * M + 1)
