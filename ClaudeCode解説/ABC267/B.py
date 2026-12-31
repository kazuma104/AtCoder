S = input()
cols = [[7], [4], [2, 8], [1, 5], [3, 9], [6], [10]]
state = "".join("1" if any(S[p - 1] == "1" for p in c) else "0" for c in cols)
print("Yes" if S[0] == "0" and "0" in state.strip("0") else "No")
