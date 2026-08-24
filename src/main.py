from utils import square, is_even, celsius_to_fahrenheit, greet

number = float(input("Enter a number:"))  

print("square:",square(number))

if is_even(number):
   print(number, "is even")
else:
  print(number, "is odd")

print("Fahrenheit equivalent:",celsius_to_fahrenheit(number))

name = input("Enter your name:")
print(greet(name))

