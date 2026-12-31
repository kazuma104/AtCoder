S = input()
ok = (S[0] == "A"
      and S[2:-1].count("C") == 1
      and sum(c.isupper() for c in S) == 2)
print("AC" if ok else "WA")
