eventotal = 0
evencount = 0
oddtotal = 0
oddcount = 0

with open("mynumbers.txt", "r") as file:
    for line in file:
        for item in line.split():
            if int(item) % 2 == 0:
                eventotal += int(item)
                evencount += 1
            else:
                oddtotal += int(item)
                oddcount += 1


if evencount > 0:
    evenaverage = eventotal / evencount
    print("Even Average:", evenaverage)


if oddcount > 0:
    oddaverage = oddtotal / oddcount
    print("Odd Average:", oddaverage)
