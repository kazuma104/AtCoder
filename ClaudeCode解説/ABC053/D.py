N = int(input())
kinds = len(set(input().split()))
print(kinds if kinds % 2 == 1 else kinds - 1)
