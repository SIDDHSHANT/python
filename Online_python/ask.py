marks = [ ]
for i in range(5):
    mark = int(input("Enter the mark: "))
    marks.append(mark)
print(marks)

total = sum(marks)
average = total / len(marks)
print("Total:", total)
print("Average:", average)
#
if average >= 75:
    print("Grade: Distinction")
elif average >= 60:
    print("Grade: First Class")
elif average >= 40:
    print("Grade: Pass")
else:
    print("Grade: Fail")