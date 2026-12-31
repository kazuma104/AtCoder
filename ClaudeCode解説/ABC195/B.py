A, B, W = map(int, input().split())
W *= 1000
low = (W + B - 1) // B
high = W // A
if low <= high:
    print(low, high)
else:
    print("UNSATISFIABLE")
