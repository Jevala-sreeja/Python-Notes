#palindrom number range 
start=int(input("enter starting Number"))
end=int(input("enter ending Number"))
for n in range(start,end+1):
    temp=n
    rev=0
    while n>0:
        digit=n%10
        rev=rev*10+digit
        n=n//10
    if rev==temp:
        print(temp,end=" ")
#palindrome Alternate numbers 
start=int(input("Enter Number"))
end=int(input("Enter Number"))
count=0
for n in range(start,end+1):
    temp=n
    rev=0
    while n>0:
        digit=n%10
        rev=rev*10+digit
        n=n//10
    if rev==temp:
        count+=1
    if count%2==0:
        print(temp,end=" ")

#Prime Number or not 
n=int(input("enter a number"))
count=0
for i in range(1,n+1):
    
    if n%i==0:
        count+=1
if count==2:
        
        print("Prime Number")
    else:
        print("not a prime number")

#prime number range

start=int(input("Enter Number:"))
end=int(input("enter a number:"))
for n in range(start,end+1):
     count=0
     for i range(1,n+1):
        if n %i==0:
          count+=1
     if count==2:
         print(count,end=" ")

 #alternate prime Numbers 
start=int(input("Enter a number"))
end=int(input("Enter a another Number:"))
count=0
for n in range(start,end+1):
    factors=0
    for i in range(1,n+1):
        if n%i==0:
            factors+=1
    if factors==2:
        count+=1
        if count%2==1:
            print(n,end=" ")