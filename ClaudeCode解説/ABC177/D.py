import sys
input = sys.stdin.readline


def main():
    N, M = map(int, input().split())
    parent = list(range(N))
    size = [1] * N

    def find(x):
        # 根(グループの代表)を探す。途中で親を付け替えて次回を速くする
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for _ in range(M):
        a, b = map(int, input().split())
        a, b = find(a - 1), find(b - 1)
        if a == b:
            continue  # すでに同じグループ
        if size[a] < size[b]:
            a, b = b, a
        parent[b] = a  # 小さいグループを大きいグループにつなぐ
        size[a] += size[b]

    print(max(size))


if __name__ == "__main__":
    main()
