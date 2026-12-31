N, K = map(int, input().split())


def ask(places):
    print("?", *places, flush=True)
    return int(input())


first = list(range(1, K + 2))
t = [ask([x for x in first if x != i]) for i in first]
total = sum(t) % 2
A = [total ^ x for x in t]
known = sum(A[:K - 1]) % 2
for i in range(K + 2, N + 1):
    A.append(ask(first[:K - 1] + [i]) ^ known)
print("!", *A, flush=True)
