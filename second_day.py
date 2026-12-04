number = int(input("Enter number"))

if number%2 == 0:
    print("Even Number ", number)
else:
    print(number," Odd Number") 


for num in range(1,number+1):
    if number% num == 0:
        print(num)