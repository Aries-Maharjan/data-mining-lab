def table(num):
    for i in range(1,11):
        print(f"{num} x {i} = {num*i}")
num = int(input("Enter a number to print its multiplication table:"))
table(num)