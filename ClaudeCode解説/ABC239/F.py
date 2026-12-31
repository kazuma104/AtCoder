import sys
input = sys.stdin.readline


def main():
    N, M = map(int, input().split())
    D = list(map(int, input().split()))
    if sum(D) != 2 * (N - 1):
        print(-1)
        return
    parent = list(range(N))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for _ in range(M):
        a, b = map(int, input().split())
        a -= 1
        b -= 1
        D[a] -= 1
        D[b] -= 1
        a, b = find(a), find(b)
        if a == b:  # 輪がある
            print(-1)
            return
        parent[a] = b
    if min(D) < 0:
        print(-1)
        return

    hands = [[] for _ in range(N)]  # かたまりごとの、余っている手
    for v in range(N):
        hands[find(v)] += [v] * D[v]
    ones = []
    many = []
    for v in range(N):
        if parent[v] == v:
            if not hands[v]:
                print(-1)
                return
            if len(hands[v]) == 1:
                ones.append(hands[v][0])
            else:
                many.append(hands[v])
    roads = []
    for hand in many:
        while len(hand) > 1:
            roads.append((hand.pop(), ones.pop()))
        ones.append(hand[0])
    roads.append((ones[0], ones[1]))
    for a, b in roads:
        print(a + 1, b + 1)


main()
