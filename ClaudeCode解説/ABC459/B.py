N = int(input())
key = "22233344455566677778889999"
print("".join(key[ord(s[0]) - ord("a")] for s in input().split()))
