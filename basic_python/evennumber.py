numbers = [1,-2,5,7,2,0,12,56]
positive_nums = [num for num in numbers if num>=0]
print(positive_nums)
negative_nums = [num for num in numbers if num<0]
print(negative_nums)
even_nums = [num for num in numbers if num%2==0]
print(even_nums)