import os

folder = "reports"

files = os.listdir(folder)

print("\n======= PHISHGUARD REPORTS =======")

if not files:
    print("No reports found.")

else:
    for i, file in enumerate(files, 1):
        print(str(i) + ".", file)

    choice = input("\nEnter report number to view: ")

    if choice.isdigit():
        number = int(choice)

        if 1 <= number <= len(files):
            filename = files[number - 1]

            with open(os.path.join(folder, filename), "r") as report:
                print("\n" + report.read())
        else:
            print("Invalid report number.")

    else:
        print("Please enter a valid number.")
