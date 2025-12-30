import csv

while True:
    print("\n1. Add Students")
    print("2. View Students")
    print("3. Search Student by ID")
    print("4 Exit")

    choice=input("Enter your choice : ")

    if choice=="1":
        with open("students.csv","a",newline="") as file:
            writer=csv.writer(file)
            sid = input("Enter student Id: ")
            name = input("Enter student Name: ")
            course = input("Enter Course: ")

            writer.writerow([sid,name,course])
        print("Student data saved successfully!")
    
    elif choice=="2":
        with open("students.csv","r") as file:
            reader=csv.reader(file)

            print("\n---- Student List ----")
            for row in reader:
                print(row)

    elif choice == "3":
     sid = input("Enter Student ID: ")

     with open("students.csv", "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if row and row[0] == sid:
                print("ID:", row[0])
                print("Name:", row[1])
                print("Course:", row[2])
                break
        else:
            print("Student not found")


    elif choice=="4":
        print("Thank you!")
        break

    else:
        print("Invalid choice,try again")
