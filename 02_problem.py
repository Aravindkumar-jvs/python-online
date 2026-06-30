#print sum
a = 10
b = 40
sum = a+b
print(sum)

'''
types of tokens 
Punctuators : are symbols to organize sentence structure in programming.
like(),{},@,[],#
python is a typed language in which you know datatype of the data
there are 2 typed languages
1.implicit - python is implicit defines automatically
2.explicit - done manually by the user he has to define the datatype
'''


'''
Expression Execution
1.string and numeric values can operate together with *
2.string and string can operate with + (concatenation joining of 2 strings)
3.Numeric values can operate with all arithmetic operators
4.Arithmetic expression with integer and float will result in float.
5.Result of division operator with two integers will be float.
6.Integer division with float and int will give int displayed as flaot
'''

'''
Input in python
input() statement is used to accept values from users using keyboard
1.string input - name =input("name: ")
1.int input - age = int(input("age : "))
3.float input :- price = float(input("price : ")

'''
#taking input from user & printing it
name = input("name : ")
age = int(input("age : "))
price = float(input("price : "))

print("my name is",name, "and I am", age, "years old")

#conditional statements
# if-elif-else (syntax)
#python is a indentation programming language(proper spacing)
'''
if(condition):
statement1
elif(condition):
statement2
else:
statementN
'''
#traffic light example

light = input("light color : ")

if(light == "red"):
    print("stop")
elif(light == "yellow"):
    print("look")
elif(light == "green"):
    print("go")
else:
    print("light is broken")
    
#conditional statement
# single line if / Ternary operator
# <var>=<val1> if <condition> else <val2>

food = input("food : ")
eat = "yes" if food == "cake" else "no"
print(eat)

# <str1> if<condition> else <str2>

food = input("food : ")
print("sweet") if food == "cake" or food == "jalebi" else print("not sweet")



#Clever If / Ternary Operator
# <var> = (fasle_val,true_val) [condition]

age = int(input("age : "))
vote = ("yes", "no") [age<18]
print(vote)