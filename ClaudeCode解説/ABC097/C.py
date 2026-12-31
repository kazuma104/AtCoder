s = input()
K = int(input())

found = set()
for i in range(len(s)):
    for length in range(1, K + 1):
        found.add(s[i:i + length])
print(sorted(found)[K - 1])
