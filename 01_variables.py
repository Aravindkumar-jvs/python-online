#first program
print("hello world") # quotes are only used to print strings

#python character set
# 1. A -Z , a-z , 0-9, whitespaces, other characters, special symbols
print("my name is aravind", "my age is 22") #in same line to print

print(60-34) #to print numbers we won't use double quotes
print(796)

# A variable is a name given to a memory location in a program.
# name = aravind where name is variable and aravind is value

name = "Aravind" 
age = 25   #rhs is stored in LHS
price = 45.99
age2 = age #using assignment operator

print(name) # here to print variables we do not use quotes
print(age)
print(price)

print("my name is :", name)
print("my age is :", age)
print(age2)

#Rules for Identifiers
#1.must start letter with A-Z , a-z, _
#2.can contain letters , digits and underscores
#3.cannot start with digits like 1variable , should not contain spaces in identifier
#4. cannot use special symbols in our identifier
#5. identifier can be of any length

print(type(name)) # python reads type inside a variable
print(type(age))
print(type(price))

#Datatypes
'''
1.integers : +ve,-ve,0
2.string   : sentence , word ,can write in single ,double,triple quotes
3.float    : decimal values like 45.77
4.boolean  : True and False
5.None     : a = None
'''

age =23
old =False
a =None
print(type(old))
print(type(a))

#keywords : keywords are reserved words in python. their are 35 keywords in pyhton.
#python is a case sensitive language like A and a is different ,where upper n lower case words are different
