# esay way for creating list,set,dictionary from a itreable

arr= [ 2,14,15,16,8]

cubes = [num**3 for num in arr]

print(cubes)

even_number = [num for num in arr if num% 2 ==0]

print(even_number)

num_gt_five = [ num for num in arr if num >5]

print(num_gt_five)

fruits = ["apple","bannana","carrot","drumstick"]

new_list = [ item.upper()for item in fruits]

print(new_list)