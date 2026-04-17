def recur(n):
    if n==1:
        return n
    else:
        return n*recur(n-1)

num=int(input("enter a num:"))
if num<0:
   print("sorry! factorial for negative numbers do not exist")
elif num==0:
    print("factorial of 0 is 1")
else:
    print("the factorial of",num,"is",recur(num))