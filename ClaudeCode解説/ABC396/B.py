st = [0] * 100
for _ in range(int(input())):
    q = input().split()
    if q[0] == "1":
        st.append(int(q[1]))
    else:
        print(st.pop())
