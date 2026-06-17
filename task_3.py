
divisor = 73 * 73 + 29

fIn = open("numbers.txt", "r")
fOut = open("result.txt", "w")

for line in fIn:
    numbers = line.split()
    for numStr in numbers:
        num = int(numStr)
        if num % 7 == 0:
            result = num * 100 / divisor
            fOut.write(str(result) + "\n")
            print(num, "->", result)

fIn.close()
fOut.close()

print("Результат сохранен в result.txt")