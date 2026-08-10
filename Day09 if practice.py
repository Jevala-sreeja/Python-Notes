#    1.Take an integer input from the user and print whether it is positive or negative.

N=int(input("enter Number"))
if N>0:
    print("postive")
else:
    print("Negative")
    
#2.Take an input number from the user and check whether it is even or odd.
N=int(input("Enter Number:"))
if N%2==0:
    print("Even Number")
else:
    print("odd number")

#3.Ask the user for their age. If the age is 18 or more, print “You are eligible to vote.”
age=int(input("Enter Your Age:"))
if age>=18:
    print("eligible to vote")
else:
    print("Not eliguble to Vote")

#4.Take marks input from the user and print:  #"Pass" if marks >= 35   "#Fail" otherwise
N=int(input("Enter Marks:"))
if N>=35:
    print("Pass")
else:
    print("Fail")

#5.Print greate ramong two
a=int(input("enter first number:"))
b=int(input("Enter second Number:"))
if a>b:
    print("a is greater ")
else:
    print("b is greater ")

#6. Check if a given number is a multiple of 5 or not.
N = int(input("Enter Number: "))

if N % 5 == 0:
    print("N is multiple of 5")
else:
    print("N is not multiple of 5")