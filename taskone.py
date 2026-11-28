def even_numbers(n):
    num = 2

    for i in range(n):
        yield num
        num = num + 2


n = int(input("Enter n: "))

for i in even_numbers(n):
    print(i)