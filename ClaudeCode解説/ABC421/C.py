N = int(input())
S = input()
A = [i for i, c in enumerate(S) if c == "A"]
print(min(
    sum(abs(a - 2 * i) for i, a in enumerate(A)),
    sum(abs(a - 2 * i - 1) for i, a in enumerate(A)),
))
