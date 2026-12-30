from itertools import permutations

N = int(input())
P = tuple(map(int, input().split()))
Q = tuple(map(int, input().split()))
all_orders = list(permutations(range(1, N + 1)))
print(abs(all_orders.index(P) - all_orders.index(Q)))
