for _ in range(int(input())):
    N = int(input())
    print(sum(int(a) % 2 for a in input().split()))
