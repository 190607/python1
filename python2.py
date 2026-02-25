

#level 1
#Print boolean expresion by comparinm=g different numbers #numbers (10>4) using all 6 comparison operators
bool1="true"
bool2="false"
print(10>4)
print(10<4)
print(10==4)
print(10!=4)
print(10<=4)
print(10>=4)

number=5
if (number>0):
    print("The number is pozitive")
else:
    print("the number is negative")


score=int (input("whats your score"))
if (score>=50):
    print("Pass")
else:
    print("fail")


num1=4
num=int(input("give me a number"))
if (num==num1):
    print("the numbers are even")
else:
    print("the numbers are not even")


#level 3
age=int(input("whats your age?"))
if(age<18):
    print("Minor")
else:
    print("adult")


num3=int(input("give me numer 1"))
num4=int(input("give me number 2"))

if(num3>num4):
    print("Number 1")
elif(num3<num4):
    print ("Number 2")
else:
    print("neither")


pass1=input("give me pass1")
pass2=input("give me pass2")
if (pass1==pass2):
    print("the passwords are the same")


grade=int(input("whats your grade"))
if(grade==100 or grade>90):
    print("a")
elif(grade==90 or grade>80):
    print("b")
else:
    print("your grade is either c,d,e or f")


temp=int(input("what the temperature"))
if (temp<10):
    print("its cold")
elif (temp==10 or temp<25):
    print("its warm")
else:
    print("its hot")


numberr=int(input("whats the number"))
if(numberr<100):
    print("The number is small")
elif(100>=temp<=1000):
    print("the number is neither big or small")
else:
    print("the number is big")

username="user"
password="user123"
username1=input("whats your username")
password1=input("whats your passowrd?")

if(username==username1 and password==password1):
    print("access granted")
else:
    print("access denied")
