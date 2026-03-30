name="Aishwarya"
age=21
city="Banglore"
interested_in_AI = True
print(name)
print(age)
print(city)
print(interested_in_AI)

price=99.99
quantity=5
product_name="Laptop"
in_stock=True
print(type(price))
print(type(quantity))
print(type(product_name))
print(type(in_stock))

a=10
b=5
print(a+b)
print(a-b)
print(a*b)
print(a/b)


name="Aishwarya"
age=21
print("My name is",name,"and my age is",age)


has_experience=True
print(has_experience)

l=["AI","ML","Data Science","SQL","Data Analysis"]
print(l)


print(l[0])
print(l[-1])

marks=[40,50,60,70]
marks.append(80)
print(marks)

for m in marks:
  print(m)


student={
    "name":"Aishwarya",
    "age":21,
    "city":"Banglore"
}
print(student)


print(student["name"])


d={
    "name":"Aishwarya",
    "marks":[89,88,99,91,90]
}
print(d["marks"])

age=21
if age >= 18:
  print("Adult")
else:
  print("Minor")

marks=89
if marks >= 50:
  print("Pass")
else:
  print("Fail")


marks=75
if marks >= 90:
  print("Grade A")
elif marks >= 75:
  print("Grade B")
else:
  print("Grade D")


def say_hello():
  print("Hello")
say_hello()


students = [
    {"name": "Aishwarya", "marks": 85},
    {"name": "Rahul", "marks": 42},
    {"name": "Sneha", "marks": 67},
    {"name": "Arjun", "marks": 33}
]
for student in students:
    if student["marks"] >= 40:
        result = "Pass"
    else:
        result = "Fail"

    print(student["name"], "-", result)


arr=[1,2,3,4,5]
n = len(arr)
if n == 0:
    print("Array is empty")
elif n == 1:
    print("Array has only one element")
else:
    print("Array has multiple elements")


arr=[1,2,3,4,5]
max_val = arr[0]
min_val = arr[0]

for i in arr:
    if i > max_val:
        max_val = i
    elif i < min_val:
        min_val = i

print("Maximum value:", max_val)
print("Minimum value:", min_val)


arr=[1,2,3,4,5]
even_count = 0
odd_count = 0

for i in arr:
    if i % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

if even_count > odd_count:
    print("More even numbers")
elif odd_count > even_count:
    print("More odd numbers")
else:
    print("Equal even and odd numbers")


a=[1,-2,3,4,-6,-8,0]
pos = neg = zero = 0

for i in a:
    if i > 0:
        pos += 1
    elif i < 0:
        neg += 1
    else:
        zero += 1

print("Positive:", pos)
print("Negative:", neg)
print("Zero:", zero)


total_sum = sum(arr)

if total_sum > 100:
    print("Sum is greater than 100")
elif total_sum == 100:
    print("Sum is exactly 100")
else:
    print("Sum is less than 100")


ch = input("Enter a character: ")

if ch in 'aeiouAEIOU':
    print("Vowel")
else:
    print("Consonant")


x = int(input("Enter x: "))
y = int(input("Enter y: "))
z = int(input("Enter z: "))

if x <= y and x <= z:
    print("x is smallest")
elif y <= x and y <= z:
    print("y is smallest")
else:
    print("z is smallest")


a = 10
b = 5
print(a+b)

name = input("Enter your name: ")
print("Hello Good Evening", name)

num1 = int(input("Enter first number: "))
num2 = int(input("Enteer Second Number: "))
print("Sum", num1 + num2)