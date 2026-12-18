"""Sequences

Write a program that reads two integer values, n1 and n2, with n1 < n2, and performs the following tasks:

    Prints all even numbers between the two provided numbers (inclusive of both), in ascending order.
    Prints all odd numbers between the two provided numbers (exclusive of both), in descending order.

    Input: 2 8

    Prints:
    2 4 6 8
    7 5 3

Note: the program should return an error message if the second number is smaller than the first."""
n1 = int(input('numer: '))
n2 = int(input('number: '))
if n1 > n2:
    print("error: n1 will be less than n2")
else:
    #print even numbers ascending (inclusive of both)
    if n1%2 == 0:
        for i in range(n1, n2+1, 2):
            print(i, end = ' ')

    else: 
        for i in range(n1+1, n2+1, 2):
            print(i, end = ' ')

    print()
    #print odd numbers descending (exclusive of both)
    if (n1-1)%2 == 1:
        for i in range(n2-1, n1, -2):
            print(i, end = ' ')
    else:
        for i in range(n2-2, n1, -2):
            print(i, end = ' ')