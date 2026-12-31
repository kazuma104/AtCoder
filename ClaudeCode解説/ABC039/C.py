S = input()

keyboard = "WBWBWWBWBWBW" * 3
names = {0: "Do", 2: "Re", 4: "Mi", 5: "Fa", 7: "So", 9: "La", 11: "Si"}

for start, name in names.items():
    if keyboard[start:start + 20] == S:
        print(name)
