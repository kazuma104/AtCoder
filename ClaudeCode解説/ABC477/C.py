import sys

data = sys.stdin.read().split()
S, T = data[1], data[2]
m = len(T)
count = [0]  # count[i] = 先頭 i か所のうち、T が始まる場所の個数
for i in range(len(S)):
    count.append(count[-1] + S.startswith(T, i))
out = []
for l, r in zip(map(int, data[3::2]), map(int, data[4::2])):
    e = r - m + 1
    out.append("Yes" if e >= l and count[e] > count[l - 1] else "No")
print("\n".join(out))
