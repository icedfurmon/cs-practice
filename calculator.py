def calculator():
        
    while True:
        print("WELCOME TO MAGIC CALCULATOR")
        print("1.substract")
        print("2.add")
        print("3.multiplication")
        print("4.divide")
        choice=int(input("enter your choice:"))
        num1=int(input("input the first number: "))
        num2=int(input("input the second number: "))
        if choice == 1:
            sum=num1-num2
            print(num1, "-", num2, "=", sum)
        if choice == 2:
            sum=num1+num2
            print(num1, "+", num2, "=", sum)
        if choice == 3:
            sum= num1*num2
            print(num1, "*", num2, "=", sum)
        if choice ==4:
            sum=num1/num2
            print(f"{num1}\{num2}= {sum}")
calculator()