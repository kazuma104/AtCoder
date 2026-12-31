S = input()
print(sum(1 for term in S.split("+") if "0" not in term))
