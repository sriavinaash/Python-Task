def name():
    global a
    a=input("enter a name:")
    print(a.capitalize())
    if a.isalpha():
        print("okay")
    else:
        print("invalid nama")
def email():
    global b
    b=input("enter a email")
    if b.endswith('@gmail.com'):
        print("ok")
    else:
        print("tryagen")
def number():
    global c
    c=input("enter a phone number")
    l=len(c)
    print(l)
    if c.isdigit() and l==10:
        print("ok")
    else:
        print("invalied number")
def birth():
    global m,d,y
    m=int(input("enter a month"))
    d=int(input("enter a date"))
    y=int(input("enter a year"))
    if m>0 and m<=12 and d>0 and d<=31:
        print(d,'-',m,'-',y)
        print("ok")
    else:
        print("invalied")    
def passwoed():
    global f
    f=(input("enter a passwoed"))
    if len(f)>=8 and f.isalnum:
        print("ok")
    else:
        print("invalied")

name()
email()
number()
birth()
passwoed()

n=open('C:\\Users\\AVINAASH\\OneDrive\\Desktop\\dell.txt',"w")
n.write(a)
n.write(b)
n.write(c)
n.write(str(m))
n.write(str(b))
n.write(str(y))
n.write(f)
n.close()







