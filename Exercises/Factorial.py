#factorial
fact = int(input("Enter a number to calculate th factorial "))
factorial =1
for i in range(fact, 1,-1):
    factorial=factorial*fact
    fact-=1
print(f"Factorial of {fact} is {factorial}")