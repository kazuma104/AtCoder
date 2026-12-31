X, Y, Z = map(int, input().split())
off, on = 0, Z
for c in input():
    off, on = min(off, on + Z), min(on, off + Z)
    if c == "a":
        off += X
        on += Y
    else:
        off += Y
        on += X
print(min(off, on))
