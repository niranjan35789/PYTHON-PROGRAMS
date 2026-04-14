#average_of_given_marks
m = int(input("m: "))
n = list(map(int,input("n: ").split()))
s = 0
def avg(*a):
    s = 0
    for i in a:
        s = s+i
    a = s//m
    return a

t = avg(*n)
print(t)



