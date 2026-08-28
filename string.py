str = "letthecatfall"
stree = str + "fromthetree"

print(stree)
print('cat'in(stree))
print(stree[:-1])
print(stree.__len__())
print(stree.index('f'))
print(stree.count('e'))
print(stree[0:4])
print(stree[::-1])
print(stree.upper())
print(stree*2)





name = 'hero'
print(name)  #replacing  a word in string
name = 'z' + name[1:]  
print(name)


name = name[:2] + 'n' + name[3:4]
print(name)

new = '\x10'
print(new)
student={1:'raj',2:'zeno'}
print(student[2])
student[3] ='ice'
print(student)
print(student.pop(3))
print(student)
student.clear()
print(student)


fruits = ('mango','orange','banana','apple')
print(fruits.index('orange'))
print(fruits[0:1])
print(fruits[0:-1]*2)
print(fruits.count('mango'))


no3= {11,22,33,66,77,98}
no2 = {44,55,66,77,98}
no2.add(37)
print(no2)
#no2.clear()
print(no2)
no3.remove(33)
print(no3)
print()

non =list(no3)
print(non)
print(non[0:2])

non1 = no2.copy()
print(non1)
print(no3.difference(no2))
print(no2.discard(98))
print(no2.intersection(no3))


#loops
#while loop
count = 0
while count<=20:
    print(count)
    count = count +1
    














