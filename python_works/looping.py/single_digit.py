
number = int(input("enter number:"))

while(number>=10):
    
 sum = 0
 
 while(number!= 0):
  
  digit = number % 10

  sum+= digit

  number = number // 10

 number = sum

print(number)

