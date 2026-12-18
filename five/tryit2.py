""" Counting spaces

Write a program using a for loop that takes in a string as input and counts the number of spaces in the provided 
string. The program must print the number of spaces counted. Ex: If the input is "Hi everyone", 
the program outputs 1."""

usr_in = input()
count = 0
for c in usr_in:
    if c == ' ':
        count += 1

print()

print(count)

# TODO: counting the number of space characters in usr_in