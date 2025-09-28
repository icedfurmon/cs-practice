try:
    with open("expression.dat", "r") as file:
        for line in file:
            line=line.strip()
            if not line:
                continue
            str_numbers, str_operations=line.split(":")
            numbers = list(map(int, str_numbers.strip().split()))
            operations = str_operations.strip().split()
            result=numbers[0]
            for i, op in enumerate(operations):
                next_num=numbers[i+1]
                if op =="+":
                    result+=next_num
                elif op=="-":
                    result-=next_num
                elif op=="*":
                    result*=next_num
            print(result)

except FileNotFoundError:
    print("File is not found")
