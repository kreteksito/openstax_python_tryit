"""Reading inputs in a while loop"""
word = input("enter 'begin' to finish this loop: ")
while word != "begin":
    word = input("enter begin to finish this loop")

print("The while loop condition has been met")