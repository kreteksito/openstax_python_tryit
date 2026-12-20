"""Printing a triangle of numbers
Write a program that prints the following output:
1 2 3 4 5 6 7 8 9
1 2 3 4 5 6 7 8
1 2 3 4 5 6 7
1 2 3 4 5 6
1 2 3 4 5
1 2 3 4
1 2 3
1 2
1
Finish!"""

i = 9

while i >= 1:
    j = 1
    while j <= i:
        print(j, end = " ")
        j += 1
    i -= 1
    print()

'''number = 9
while number >= 1:
    for i in range(1,number+1):
        print(i, end = ' ')
    print()
    number -= 1'''
