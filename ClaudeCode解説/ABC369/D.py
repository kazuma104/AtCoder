N = int(input())
even, odd = 0, -10**18
for a in map(int, input().split()):
    even, odd = max(even, odd + 2 * a), max(odd, even + a)
print(max(even, odd))
