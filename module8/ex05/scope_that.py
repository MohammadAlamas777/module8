#!/usr/bin/env python3

def add_one(num):
    num = num + 1
    print(f"Inside the function: {num}")

my_number = 5
print(f"Before the function: {my_number}")
add_one(my_number)
print(f"After the function: {my_number}")   