def printPrimeNumbersFrom1to250AndWriteTheResultToResultFile():
    f = open("result.txt", "w")
    for number in range(1, 251):
        isPrime = True
        for i in range(2, number):
            if number % i == 0:
                isPrime = False
                break
        if isPrime == True and number > 1:
            f.write(f"{number}\n")
    f.close()




if __name__ == "__main__":
    printPrimeNumbersFrom1to250AndWriteTheResultToResultFile()
