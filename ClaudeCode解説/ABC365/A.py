Y = int(input())
leap = (Y % 4 == 0 and Y % 100 != 0) or Y % 400 == 0
print(366 if leap else 365)
