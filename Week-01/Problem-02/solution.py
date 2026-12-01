n = int(input())
chera = []

for _ in range(n):
    ans = input().split()

    if ans[0] == "insert":
        chera.insert(int(ans[1]), int(ans[2]))
    elif ans[0] == "print":
        print(chera)
    elif ans[0] == "remove":
        chera.remove(int(ans[1]))
    elif ans[0] == "append":
        chera.append(int(ans[1]))
    elif ans[0] == "sort":
        chera.sort()
    elif ans[0] == "pop":
        chera.pop()
    elif ans[0] == "reverse":
        chera.reverse()