S = input()
b = (S.find("B") + S.rfind("B")) % 2 == 1
k = S.find("R") < S.find("K") < S.rfind("R")
print("Yes" if b and k else "No")
