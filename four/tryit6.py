"""Color wavelengths"""

color = int(input())

if color < 450:
    print('Violet')
elif color < 485:
    print('Blue')
elif color < 500:
    print('Cyan')
elif color < 565:
    print('Green')
elif color < 590:
    print('Yellow')
elif color < 625:
    print('Orange')
else:
    print('Red')

"""
color_wl = int(input("Color wavelengths: "))
color = ""
if 380 <= color_wl <= 449:
    color = "Violet"

elif 450 <= color_wl <= 484:
    color = "Blue"

elif 485 <= color_wl <= 499:
    color = "Cyan"

elif 500 <= color_wl <= 564:
    color = "Green"

elif 565 <= color_wl <= 589:
    color = "Yellow"

elif 590 <= color_wl <= 624:
    color = "Orange"

elif 625 <= color_wl <= 750:
    color = "Red"

print(color)"""