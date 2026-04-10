# list
'''
Sequence type of data type
it will store multiple values in a sequence
it will maintain the insertion order
it will accept the duplicate values
list is dynamic. you can store multiple type of values
list also can be a mutable

FILO or LIFO


'''

age = 55
print(type(age))

stds_age = [22, 23, 44, 55, 88, 99, 33, 11]

print(age)
print(stds_age)
print(stds_age[-4])
print(stds_age[4])
print(stds_age[5])

stds_age.append(77)
print(stds_age)
stds_age.append(101)
print(stds_age)

stds_age.pop()
print(stds_age)

stds_age.insert(5, 24)
print(stds_age)
stds_age.remove(23)
print(stds_age)
stds_age.append(485.902)
print(stds_age)
stds_age.append([45, 37, 62, 12, 83939393989876999.838393939398399393939339, [73939, 8383, 8383, 8393, 99, 93736, 92065]])
print(stds_age)
print(stds_age[10][-1][3])

print(stds_age[-1][-1].sort())
print(stds_age[-1][-1])

std_mark =[886, 425, 785, 925, 7.54, 680]

std_mark.reverse()
std_mark.sort(reverse=True)
print(std_mark)
#std_mark.clear()
print(std_mark)

print(std_mark.__add__(std_mark))
print(std_mark)

# std_mark.append(stds_age)
# print(std_mark)
print(std_mark.extend([7339393, 9393, 8393, 99211, 893]))
print(std_mark)







