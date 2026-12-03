x = int(input())
for i in range (x, -1, -1):
    if i > 0:
        print(f"{i} days until holidays")
    else:
        print("happy holidays")