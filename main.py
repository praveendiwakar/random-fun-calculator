import random
import math

lucky_number = random.randint(1, 10)
print(f"your lucky number is {lucky_number} ")

fun_choices = ["play games", "read book",  "solve puzzle", "do art"]
random_activity = random.choice(fun_choices)
print(f"your random activity is {random_activity}")

print("\n Guess the number from 1-5")
secret_number = random.randint(1, 5)

while True:
    guess = int(input("guess a number: "))
    if guess == secret_number:
        print("correct, you guessed it right!")
        print(f"the secret number was {secret_number}")
        break
    else:
        print("try again")

decimal_number = float(input("enter a decimal number: "))
print("ceiling value: ", math.ceil(decimal_number))
print("floor value: ", math.floor(decimal_number))

x = 10
y = -5

print("copysign result: ", math.copysign(x, y))

negative_number = int(input("enter a negative number: "))
print("absolute value: ", math.fabs(negative_number))

num1 = int(input("enter first number for GCD: "))
num2 = int(input("enter second number for GCD: "))

print("GCD of the 2 numbers is:", math.gcd(num1 , num2))

print("=== SUMMARY ===")
print(f"lucky number: {lucky_number}")
print(f"random activity: {random_activity}")
print(f"secret number: {secret_number}")

 