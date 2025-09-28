filename = input("Enter the report filename: ")

try:
    with open(filename, "r") as file, open("correct-reports.dat", "w") as correct_file:
        total_reports = 0
        correct_reports = 0

        for line in file:
            levels = list(map(int, line.strip().split()))
            total_reports += 1

            is_increasing = True
            is_decreasing = True
            valid_differences = True

            for i in range(len(levels) - 1):
                diff = levels[i + 1] - levels[i]

                if diff > 0:
                    is_decreasing = False
                elif diff < 0:
                    is_increasing = False
                else:
                    is_increasing = False
                    is_decreasing = False
                    valid_differences = False

                if abs(diff) < 1 or abs(diff) > 3:
                    valid_differences = False

            if (is_increasing or is_decreasing) and valid_differences:
                correct_reports += 1
                correct_file.write(" ".join(map(str, levels)) + "\n")

        percentage = (correct_reports / total_reports) * 100 if total_reports else 0
        print(f"Read {total_reports} reports: {percentage:.2f}% correct")

except FileNotFoundError:
    print("File not found. Please check the filename.")
