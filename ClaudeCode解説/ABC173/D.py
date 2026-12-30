def main():
    N = int(input())
    A = sorted(map(int, input().split()), reverse=True)

    # 1人目は 0。以降は A[0], A[1], A[1], A[2], A[2], ... を順に得る
    # つまり i 番目(0始まり)に到着した人が得る値は A[i // 2]
    ans = 0
    for i in range(1, N):
        ans += A[i // 2]
    print(ans)


if __name__ == "__main__":
    main()
