def add (P,Q):
    #this function is used for adding two numbers
    return P+Q
def substract (P,Q):
    #this function is used for substracting two numbers
    return P-Q
def multiply (P,Q):
    #this function is used for multiplying two numbers
    return P*Q
def divide (P,Q):
    #this function is used for dividing two numbers
    return P/Q

#now we will take inputs from the user
print ('please seect the operation.')
print("a. add")
print("b. substract")
print("c.multiply")
print("d.divide")

choice= input("please enter choice(a/b/c/d):")

num_1 = int(input("please enter the first number"))
num_2= int(input("please enetr the second number:"))

if choice =='a':
    print(num_1, "+", num_2, "=", add (num_1, num_2))

elif choice =='b':
    print(num_1, "-", num_2, "=",substract  (num_1, num_2) )

elif choice =='c':
    print(num_1, "*", num_2, "=", multiply (num_1,num_2))

elif choice =='d':
    print(num_1, "/", num_2 ,"=", divide (num_1, num_2))
else:
    print("this is an invalid input")