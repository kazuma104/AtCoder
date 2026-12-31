N, A = map(int, input().split())
end = 0
for t in map(int, input().split()):
    end = max(end, t) + A
    print(end)
