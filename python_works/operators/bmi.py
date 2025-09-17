
#BMI = weight_in_kg / height_in_m**2

#read weight

#read height

weight_in_kg = int(input("enter weight in kg:"))

height_in_cm = int(input("enter height in cm:"))

height_in_meter = height_in_cm / 100

BMI = weight_in_kg / height_in_meter**2

print("person with height",height_in_meter,"and weight",weight_in_kg,"BMI=",BMI)