names = ["John", "Oscar", "Jacob"]
file = open("names.txt", "w")
for name in names:
    file.write(name + "\n")
file.close()
file = open("names.txt", "r")
lines = file.readlines()
for line in lines:
    print(line.strip())
file.close()
