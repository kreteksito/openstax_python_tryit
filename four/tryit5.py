"""Crochet hook size conversion
"""
size = input("size: ")
diameter = 0

if size == "B":
    diameter = 2.25

elif size == "C":
    diameter = 2.75

elif size == "D":
    diameter = 3.25

elif size == "E":
    diameter = 3.5

elif size == "F":
    diameter = 3.75

elif size == "G":
    diameter = 4.0

else: 
    diameter = -1.0

print(diameter, "mm")