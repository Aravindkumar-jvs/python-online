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