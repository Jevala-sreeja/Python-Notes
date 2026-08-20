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

