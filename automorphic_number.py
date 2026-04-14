#automorphic_number
n = int(input("n : "))
r1 = n%10
s = n*n
r2 = s%10
if(r1==r2):
    print("an")
else:
    print("nan")