#Grade calculator

'''
m = int(input())
if m>=90 and m<=100:
    print("grade A")
elif m>=80 and m<=89:
    print("Grade B")
elif m>=60 and m<=79:
    print("Grade C")
elif m>=40 and m<=59:
    print("Grade D")
elif m > 101:
    print("Invalid")   
else:
    print("FAIL")            
'''

#(+ve,-ve)Even & (+ve,-ve)Odd

'''
num = int(input())
if num > 0 and num%2 == 0:
    print("+ve Even")
elif num < 0 and num%2 == 0:
    print("-ve Even")   
elif num > 0 and num%2 == 1:
    print("+ve Odd")
elif num < 0 and num%2 == 1:
    print("-ve Odd")
else:
    print("Not +ve & -ve")    
         
'''
 
#Using nested if (+ve,-ve)Even & (+ve,-ve)Odd

n = int(input())
if n%2 == 0:
    if n > 0:
        print("+ve Even")
    else:
        print("-ve Even")
else:
    if n < 0:
        print("-ve Odd")       
    else:
        print("+ve Odd")         
