sofiaincome = 0
emmaincome = 0
oliviaincome = 0


print("Income:")
with open("pay.txt", "r") as file:
    for line in file:
        line = line.split()
        if line[0] == "Sofia":
            sofiaincome += int(line[1]) * int(line[2])
        elif line[0] == "Emma":
            emmaincome += int(line[1]) * int(line[2])
        elif line[0] == "Olivia":
            oliviaincome += int(line[1]) * int(line[2])

print("Sofia: £" + str(sofiaincome))
print("Emma: £" + str(emmaincome))
print("Olivia: £" + str(oliviaincome))