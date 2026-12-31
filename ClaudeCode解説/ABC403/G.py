import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    left, right = [0, 0], [0, 0]  # 0 番目の頂点は「空」、1 番目が根
    count, odd, even = [0, 0], [0, 0], [0, 0]
    z = 0
    out = []
    for y in data[1:]:
        x = (y + z) % 10**9 + 1
        v = 1
        path = []
        for b in range(29, -1, -1):  # 上の桁から順に下りる
            path.append(v)
            side = right if x >> b & 1 else left
            u = side[v]
            if u == 0:
                u = len(count)
                side[v] = u
                left.append(0)
                right.append(0)
                count.append(0)
                odd.append(0)
                even.append(0)
            v = u
        if count[v]:
            even[v] += x
        else:
            odd[v] += x
        count[v] ^= 1
        for v in reversed(path):
            a, b = left[v], right[v]
            count[v] = count[a] ^ count[b]
            if count[a]:
                odd[v] = odd[a] + even[b]
                even[v] = even[a] + odd[b]
            else:
                odd[v] = odd[a] + odd[b]
                even[v] = even[a] + even[b]
        z = odd[1]
        out.append(z)
    print("\n".join(map(str, out)))


main()
