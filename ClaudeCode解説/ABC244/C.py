N = int(input())
used = set()
number = 1
while True:
    while number in used:
        number += 1
    print(number, flush=True)
    used.add(number)
    x = int(input())
    if x == 0:
        break
    used.add(x)
