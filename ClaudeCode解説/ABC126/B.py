S = input()
mmyy = 1 <= int(S[:2]) <= 12
yymm = 1 <= int(S[2:]) <= 12
if yymm and mmyy:
    print("AMBIGUOUS")
elif yymm:
    print("YYMM")
elif mmyy:
    print("MMYY")
else:
    print("NA")
