n, m = map(int, input().split())
short = n % 12 * 30 + m * 0.5
long = m * 6
d = abs(short - long)
print(min(d, 360 - d))
