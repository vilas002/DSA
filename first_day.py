my_array = [7,8,9,1,2,4,5,7];
for num in my_array:  # linear time only one loop is used here
    print(num, end=" ")

sum_num = 0
for n in my_array: ##same Senario linear time 
    sum_num += n 
print(sum_num, end=" ")    

largest_num = my_array[0]; ## here it constant time
for i in my_array: ## here linear time only one loop is used
    if i > largest_num:
        largest_num = i 
print(largest_num)        
