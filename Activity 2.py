num1=int(input("Enter a number(numerator): "))
num2=int(input("Enter a second number(denominator): "))
if num1%num2==0:
    print("\n" +str(num1)+ " is divisible by " +str(num2))
else:
    print("\n" +str(num1)+ "is not divisible by " +str(num2))