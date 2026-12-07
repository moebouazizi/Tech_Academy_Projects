#this year is an integer
this_year = 2026
#chaine is a strig
chaine = "Canada "
#reel is a real
reel = 67.67

#now printing all variables
print(this_year, "is an integer.") 
print(f"{chaine} is a string.")
print(f"this is a real : {reel:.2f}")

#let's use the operators
next_year = this_year + 1
print(chaine*2)
double = reel * 3
half = reel / 2
six_seven = reel

#use logical operators
a = True
b = 2 < 3
res = a and b
res = a or b
c = not (a and b)

#conditional statement, get the state of the water
temp = 15
if temp < 0:
    state = "solid."
elif temp < 100:
    state = "liquid."
else: 
    state = "gas"
print("water is", state)

#while loop
#take a positif number as an input
n = int(input("Plz enter a positif number: "))
while n < 0:
    print("the number you entered is negetif.")
    n = int(input("Plz enter a positif number: "))
from math import sqrt
s = sqrt(n)

#for loop
#take a number and show it's table de multiplication
n = int(input("Plz enter a number between 0 and 10: "))
for i in range (0, 11, 1):
    print(n ,"x", i, "=", n * i)

#List task
print("___________________________________________________")
fruits = ["apple", "banana", "strawberry", "blueberry"]
for fruit in fruits:
    print(fruit)

#Tuple task
print("___________________________________________________")
cities = ("Toronto", "London", "Salalah", "Paris")
for c in cities: 
    print(c)

#Function task
print("___________________________________________________")
def what_is_your_name():
    name = input("what's your name?: ")
    print("Nice to meet you,", name)
    return name
who = what_is_your_name()
l = len (who)
print(f"{who} has {l} caracteres.")