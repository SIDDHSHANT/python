def multi(*nums):
    multiply = 1
    for num in nums:
        multiply *= num

    return multiply

print(multi(1,2,3))