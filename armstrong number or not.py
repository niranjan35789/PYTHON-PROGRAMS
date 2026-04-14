#armstrong number or not
num = int(input("num: "))
req = num
n=num
sum=0
m=0
while(num!=0):
    m = m+1
    num=num//10

while(n!=0):
    rem=n%10
    sum=sum+pow(rem,m)
    n=n//10

if(sum==req):
    print(f"{req} is the armstrong number")

else :
    print(f"{req} is not the armstrong number")
    
    