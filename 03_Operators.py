# Types of Operators 
#   :- An operator is a symbol that performs a certain operation between operands.
 
#  1.Arithmetic operators (+,-,*,/,%,**)
#  2.Relational / comparison operators (==,!=,>,<,>=,<=)
#  3.assignment operators (=,+=,-=,*=,/=,%=,**=)
#  4.logical operators (not,and,or)

a = 5
b = 2
print(a+b)
print(a-b)
print(a*b)
print(a/b) #divide always we get float value
print(a%b) #modulo finds remainder
print(a**b) #a^b

#relational operator
a = 50
b = 20
print(a == b) #equal to :false
print(a != b) #not equal to : true
print(a >= b) #true
print(a <= b) #false

#assignment operator
num = 10
num += 10 #assign add=20
print("num :",num)

#logical operator
a = 50                 #NOT
b = 30
print(not False)
print(not (a>b)) #returns opposite answer 

val1 = True             #AND
val2 = True
print("and operator:", val1 and val2)
#gives only true when when both the values are TRUE


val1 = True             #OR
val2 = False
print("and operator:", val1 and val2)
print("or operator:", val1 or val2)
#OR - if any one value is true, then it returns true

'''
type Conversion
 - TC is the process of converting a value from one data type to another.
 there are 2 types in python:
     1.Implicit type conversion - python automatically converts one data type to another when needed.
     2.Explicit type conversion - programmer converts the data type manually using built-in functions.
'''
# Two types of conversion in python are:
#     1.type conversion - python interpreter does automatically
#     2.casting conversion - manually does the operations as a programmer

#type conversion
a = int("2") #here we converted string into int datatype
b = 4.25
print(type(a))
print(a+b)

a = 4.9 #EX:2
a = str(a)
print(type(a))
print(a)

#Input in python
# input() - result for input() is always a str
# int(input())
# float(input())

name = input("enter your name:")
print("welcome",name)

val = input("enter some value:")
print(type(val), val) #"25" "45.55" converts into str.

val = float(input("enter some value:"))
print(type(val),val) #here it converts into float using type conversion


#practice
#write a program to input 2 numbers and print their sum.
num1 = int(input("enter first number :"))
num2 = int(input("enter second number :"))

print("sum =", num1+num2)

# 2. WAP to input side of a square & print its area.

side = float(input("enter square side : "))
print("area =", side*side) # or side ** 2

# 3. WAP to input 2 floating point numbers & print their average.
a = float(input("enter 1st floating point number:"))
b = float(input("enter 2nd floating point number:"))
avg = (a+b)/2
print("average:", avg)

# 4.WAP to input 2 int numbers, a and b.
# print True if a is greater than or equal to b. if not print False.

a = int(input("enter first:"))
b = int(input("enter second:"))
print(a>=b)


