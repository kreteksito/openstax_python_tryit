"""Ping values

The program report a ping using a conditional expression"""

ping = int(input("ping: "))
ping_report = "low to average" if ping < 150 else "too high"

print ("ping is", ping_report)
