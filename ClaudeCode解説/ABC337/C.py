N = int(input())
A = list(map(int, input().split()))
after = [0] * (N + 1)
first = 0
for i, a in enumerate(A, 1):
    if a == -1:
        first = i
    else:
        after[a] = i
line = []
person = first
while person:
    line.append(person)
    person = after[person]
print(*line)
