X, A, B = map(int, input().split())
late = B - A
if late <= 0:
    print("delicious")
elif late <= X:
    print("safe")
else:
    print("dangerous")
