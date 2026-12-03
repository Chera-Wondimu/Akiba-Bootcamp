n = int(input())
phone_book = {}
for i in range(n):
    name, number = input().split()
    phone_book[name] = number
while True:
    try:
        name = input()
        if name in phone_book:
            print(name + "=" + phone_book[name])
        else:
            print("Not found")
    except EOFError:
        break