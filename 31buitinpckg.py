import random
import datetime
import os

integer=random.randint(1,20)
print(f"Random integer between 1 and 20: {integer}")
ran=random.randrange(1,51,2)
print(f"Random integer between the range(step=2): {ran}")
choice=random.choice(["red","green","blue"])
print(f"Random color RGB: {choice}")
num=[1,2,3,4,5]
shuff=random.shuffle(num)
print(f"Random shuffle: {shuff}")

now=datetime.datetime.now()
print(f"Time now: {now}")
dandt=datetime.datetime.today()
print(f"Date and time: {dandt}")

current=os.getcwd()
print(f"Current directory: {current}")
name=os.name
print(f"Name of the OS: {name}")
