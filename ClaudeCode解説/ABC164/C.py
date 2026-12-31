import sys

N, *names = sys.stdin.read().split()
print(len(set(names)))
