N = int(input())
W = set(input().split())
print("Yes" if W & {"and", "not", "that", "the", "you"} else "No")
