from collections import Counter

N, K = map(int, input().split())
count = Counter(input().split())
numbers = sorted(count.values(), reverse=True)
print(sum(numbers[K:]))
