N, M = map(int, input().split())
S = input()
T = input()
print((not T.startswith(S)) * 2 + (not T.endswith(S)))
