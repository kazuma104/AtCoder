A, B = input().split()

A = int(A)
C = A*int(B[0])*100 + A*int(B[2])*10 + A*int(B[3])

print("{}".format(C//100))