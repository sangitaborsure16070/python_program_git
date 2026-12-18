# # sep parameters 

# print("hii,world", sep="-")
# print("a",'b','c', sep="/")
# print("kanha", 'krishna','krishnika', sep="-")

# # end parameters 
# print(" welcome to python ")
# print(" i am a roboat " ,end="")
# print(" i am very bad girl")

# # new line 
# print("hello  \n world")
# print('welcome to python \n python is simple language ')

# # input user 

# a=int(input("enter value 1:"))
# b=int(input("enter value 2:"))
# print(a+b)

# a=float(input("enter value 1:"))
# b=float(input("enter value 2:"))
# print(a+b)

# num=int(input("enter your number"))

# str1=input("enter your string ")
# print(str1)

# a=eval(input("enter a value 1:"))
# b=eval(input("enter a value 2:"))
# print(a+b)

# # variables 
# a="python"
# print(a)

# s="shree is a bad girl"
# print(s)

# n=" shree is a angry girl"
# print(n)

# # local variable
# def f():
#     s="hello world"
#     print(s)
# f()     

# # global variable 
# x=5
# y=10
# def sum():
#     sum=x+y
#     return sum 
# print(sum()) 

# # operators 
# # arithmatic operators
# a=20
# b=30
# print("addition:",a+b)
# print("substration:",a-b)
# print("multipalication:",a*b)
# print("division",a/b)
# print("floor division",a//b)
# print("exponent",a**b) 
# print("modulus",a%b)
 
# # comparison operators 
# a=10
# b=20
# print("greater than",a<b)
# print("less than",a>b)
# print("greater than equal to",a<=b)
# print("less than equal to",a>=b)
# print(" not equal to",a!=b)
# print("equal to",a==b) 

# # assigement operators 

# x=5
# print(x)

# x=x+5
# print(x)    

# x=x-6
# print(x)

# # logical operators 
# x=10
# y=20
# print( x==y and x==y )
# print(x<y or x>y)
# print(not x>y)

# # membership operators 
# a='hello  world '
# print('h' in a)
# print('llo' not in o)

# # identify  operators
# string=" welcome to python "
# print('s' is s)
# print('s' is not on)

# # bitwise operators 

# # datatype 
# # string 
# s=" this is a string "
# print(s)

# s="a multiline string"
# print(s)

# # list 
# list1=[1,2,3,4,5]
# print(list1)

# list=[]
# print(" iitial blank list :")
# print(list)


'''for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i) 
        
 
month = int(input("Enter month number (1-12): "))

if month in (1, 3, 5, 7, 8, 10, 12):
    print("31 days")

elif month in (4, 6, 9, 11):
    print("30 days")

elif month == 2:
    year = int(input("Enter year: "))

    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        print("29 days")
    else:
        print("28 days")

else:
    print("Invalid month")
       

total = int(input("Enter total working days: "))
absent = int(input("Enter absent days: "))

if total <= 0 or absent < 0 or absent > total:
    print("Invalid input")
else:
    present = total - absent
    percentage = (present / total) * 100

    print("Attendance:", round(percentage, 2), "%")

    if percentage >= 75:
        print("Eligible for exam")
    else:
        print("Not eligible for exam")

n = int(input("Enter number of items: "))
total = 0

for i in range(n):
    price = float(input("Enter unit price: "))
    quantity = int(input("Enter quantity: "))

    if price < 0 or quantity < 0:
        print("Invalid price or quantity")
        continue

    cost = price * quantity

    if 5 <= quantity <= 10:
        discount = cost * 0.10
    elif quantity > 10:
        discount = cost * 0.20
    else:
        discount = 0

    final_cost = cost - discount
    total += final_cost

    print("Item cost:", final_cost)

print("Total shopping cost:", total)


text = input("Enter a string: ")

count = 0

for ch in text:
    if ch in "aeiouAEIOU":
        count += 1

print("Total vowels:", count)



for i in range(1,10):
    if i%3==0 and i%5==0:
        print("fizzbuzz")
        
    elif i%3==0:
        print("fizz")
        
    elif  i%5==0:
        print("buzz")
        
    else:
        print(i)         
        '
for i in range(1,100):
        if i%3==0 and i%5==0:
            print("fizzbuzz")
            
        elif i%3==0:
            print("fizz")
            
        elif i%5==0:
            print("buzz")
          
        else:
            print(i)              
            
       
m=int(input("enter a number"))
if m==2:
 y=int(input("year"))
 leap=(y%400==0) or (y%4==0 and y%100!=0)
 print(29 if leap else 28)
elif m in [4,6,9,11]:
 print(30)
else:
    print(31)    
    
total=int(input("enter total "))
absent=int(input("absent"))    
perc=((total-absent)/100)*100
print(f"attendance:{perc}%")
print("eligible" if perc>= 75 else "not eligible")

n=int(input("how many items :"))
total=0
for i in range (n):
    
    
words=("apple","cat","dog","mango")
words=sorted(words,key=lambda x:(len(x),x))
print(words)

data=[(1,2),(2,3),(3,4)]
data=sorted(data,key=lambda x:x[1])
print(data)

def count_char(s,ch):
    c=0
    for i in s:
        if i==ch: c+=1
    return c 
    print(count_char("a",'apple'))
    
def classify(s):
    alpha=digit=special=0
    for ch in s:
     if ch.isalpha(): alpha+=1
     elif ch.isdigit(): digit+=1
    else:
        special+=1
    return alpha,digit,special   
print(classify("abc@#")) 
    
    
s=input("string")    
count=0
for ch in s:
    if ch in "aeiouAEIOU":
     count +=1
    print(count)
    
def low_stock(stock,threshold):
    res=[]    
    for product ,qty in stock.item():
       if qty<threshold:
           res.append(product) 
    return s    
print(low_stock({"apple:":2,"mango":4},5) )      

def max_num(list):
    m=list[0]
    for  x in list:
        if x>m :m=x
    return m
print(max_num([1,2,4,6,8]))
 
n=int(input("enter any number"))     
temp=n
rev=0 
while temp>0:
    rev=rev*10 + temp%10
    temp//=10
    
n=int(input("how many items "))
total=0
for i in range(n):
    price=float(input("price"))
    qty=int(input("qty"))
    if 5<=qty <=10:
        total+=price*qty*0.9
    elif qty >=10:
        total+=price*qty*0.8
    else:
        total+=price*qty
        print(total)          
           
for i in range(1,100):
    if i%3==0 and i%5==0:
        print("fizzbuzz")
        
    if i%3==0:
        print("fizz")
        
    elif i%5==0:
        print("buzz") 
        
    else:
        print(i)          
        
        
n=int(input("enter a number")) 
temp=n 
rev=0
while temp>0:
    rev=rev*10 +      temp=%10
    temp//=10
    print("") '''
    
print("hello",sep="+");    
print(" hello , hii, welcome to pune",sep="&");
print(" welcome to pune", sep="%");

a=30
b=50
print("adition",a+b);
print("substration",a-b);
print("multipalication",a*b);
print("division",a/b);
print("floor division",a%b);
print("exponent",a**b);