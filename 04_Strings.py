#String is data type that stores a sequence of characters.
# escape sequence characters - \n for next line 

str1 = "this is a string.\naravind"
print(str1)

#basic operations of string
# 1.concatenation - to add string's
# 2.length of str - len(str)
print(len(str1))

# Indexing - assign positions to strings, starts from 0.
str = "aravind kumar"
ch = str[6]
print(ch)

#Slicing - Accessing parts of a string +ve index
str = "apna college"
print(str[1:4])
print(str[5:]) #[5:len(str)]

# Slicing Negative index ,starts from -1 from last letter

str = "Apple"
print(str[-3:-1])

#string Functions
# 1) str.endswith("er.")
str = "i am studying python from apna college"
print(str.endswith("ege"))

# 2) str.capitalize()
str = "aravind"
print(str.capitalize())

# 3) str.replace(old,new)
str = "aravind is good boy"
print(str.replace("good","bad"))

#4) str.find(word) - returns 1st index of 1st occurrer
str = "aravind is good boy"
print(str.find("s"))

#5) str.count("am") - counts occurrences
str = "aravind is good boy"
print(str.count("a"))

#practice
#1. WAP to input user's first name & print its length

name = input("enter your name: ")
print("length of your name is: ",len(name))

#2. WAP to find the occurrence of '$' in a String.

str = "hi , $I am aravind$ kumar$$ a $tudent"
print(str.count("$"))
