X, Y, A, B = map(int, input().split())
count = 0
while X * A < Y and X * A <= X + B:
    X *= A
    count += 1
print(count + (Y - 1 - X) // B)
