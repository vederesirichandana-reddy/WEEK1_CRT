n = int(input())

for i in range(1, n+1):
    if i <= 3:
        print("*", end=" ")
    elif i >= 4 and i <= 8:
        print("$", end=" ")
    elif i >= 9 and i <= 11:
        print("@", end=" ")
    else:
        print("#", end=" ")