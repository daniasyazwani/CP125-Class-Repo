# Lab 04 Exercise 1: Above the Class Average
def count_above_average(marks):
    if len(marks) == 0:
        return 0
    average = sum(marks)/len(marks)
    count = 0
    for mark in marks:
        if mark > average:
            count += 1
    return count
result = count_above_average([60, 80, 70, 90])
print(result)



    