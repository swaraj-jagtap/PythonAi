def greet():
    print("hello!")

greet()

def check_weather():
    temp=30
    if temp >25:
        print("its hot!")
    else:
        print("its nice whether")
    
check_weather()


#parameters
def greet(name):
    print(f"Hello,{name}")

greet("swaraj")
greet(name="Aryan")

def calculate_total(price,tax_rate,discount):
    tax = price*tax_rate
    final_price = price+tax -discount
    print(f"Total: ${final_price}")

calculate_total(price =100,tax_rate=0.08,discount=10)


# *****************************************************************


from math import sqrt ,pi
sqrt(16)

import random
number = random.randint(1,10)
choice = random.choice(["apple","banana","orange"])

import datetime
today =datetime.date.today()
print(today)

import os
current_dir =os.getcwd()
print(current_dir)