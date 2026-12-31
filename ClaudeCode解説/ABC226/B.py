import sys

data = sys.stdin.read().split("\n")
N = int(data[0])
print(len({line.strip() for line in data[1:N + 1]}))
