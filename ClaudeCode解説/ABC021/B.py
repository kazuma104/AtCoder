N = int(input())
a, b = map(int, input().split())
K = int(input())
P = list(map(int, input().split()))
visited = [a, b] + P
print("YES" if len(set(visited)) == len(visited) else "NO")
