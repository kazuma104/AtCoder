import sys
input = sys.stdin.readline

N = int(input())
total = {}
for _ in range(N):
    s, c = map(int, input().split())
    low = s & -s  # s に含まれる 2 のべき乗
    odd = s // low
    total[odd] = total.get(odd, 0) + c * low
print(sum(bin(x).count("1") for x in total.values()))
