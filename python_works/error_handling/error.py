# try:
#     doubtfull code

# except:
#     handling code

num1 = int(input("enetr number1:"))

num2 = int(input("enetr number2:"))

try:
    
    div_res = num1/num2
    
    print(div_res)

except Exception as e:

    num2 = int(input("enter num2:"))

    div_res = num1/num2

    print(div_res)

finally:

    print("send a text message")

    print("send email")