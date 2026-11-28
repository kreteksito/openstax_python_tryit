"""sum of odd numbers

Write a program that reads two integer values, n1 and n2. Use a while loop to calculate the sum of odd
numbers between n1 and n2 (inclusive of n1 and n2). Remember, a number is odd if number % 2 != 0."""

n1 = int(input())
n2 = int(input())

sum = 0

while n1 <= n2:
    if n1 % 2 != 0:
        sum += n1
    n1 += 1

print("the suma of odd numbers is: ", sum)