'''TRY IT
Printing two triangles
Write a program that prints the following output using nested while and for loops:
****
***
**
*
++++
+++
++
+'''

'''character = ''
for c in range(2):
    if c == 0:
        character = '*'
    else:
        character = '+'
    i = 4
    while i >= 1:
        print(i * character)
        i -= 1'''

character = ''
for c in range(2):
    if c == 0:
        character = '*'
    else:
        character = '+'

    i = 4
    while i >= 1:
        print(character * i)
        i -= 1