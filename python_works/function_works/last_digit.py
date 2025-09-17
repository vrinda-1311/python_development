#create  a funcion last_digit_max with two para num1 num2
#function shoukd return num1 if last digit of num is >last didit of num2 else
#return num2

def last_digit_max(num1,num2):

    #number1 = num1 % 10

    #number2 = num2 % 10

    #if number1 > number2 :

        #return num1 
    #else:
        
        #return num2
       
#print(last_digit_max(127,435))


       return f"{num1} largest" if num1 %10 > num2 % 10 else f"{num2}largest"

print(last_digit_max(127,345))


