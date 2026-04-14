#anagram_or_not_a_anagram
s1 = input("s1: ")
s2 = input("s2: ")


def anagram(a,b):
    a = sorted(a)
    b = sorted(b)
    if a==b:
        print("anagram")
    else:
        print("not annagram")
    
anagram(s1,s2)