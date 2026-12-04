number = int(input("Enter number"))

if number%2 == 0:
    print("Even Number ", number)
else:
    print(number," Odd Number") 

## factors
for num in range(1,number+1):
    if number% num == 0:
        print(num)

# prime number logic
count = 0
for n in range(1, number+1):
    if number% n == 0:
        count += 1
if count == 2:
    print("Prime Number")    
else:
    print("Not a Prime number")       
    