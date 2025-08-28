import numpy as np

students = int(input("Enter number of students: "))
subjects = int(input("Enter number of subjects: "))

marks = np.zeros((students,subjects ), dtype=int)

for i in range(students):
    print(f"\nEnter marks for Student {i+1}:")
    stu_marks=[]
    for j in range(subjects):
        while True:
            s= int(input(f" Subject {j+1}: "))
            if 0<= s <=100:
                stu_marks.append(s)
                break
            else:
                print("invalid marks")
                marks.append(stu_marks)
print("\n--- Marks Data (Students x Subjects) ---")
print(marks)            
while True:
    print("\nChoose an option:")
    print("1. View marks of a student")
    print("2. View marks of a subject")
    print("3. Update marks (Re-evaluation)")
    print("4. Pass/Fail Check")
    print("5. Student-wise Total and Average")
    print("6. Subject-wise Highest and Lowest")
    print("7. Overall Class Performance")
    print("8. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        s = int(input("Enter student number: "))
        if 1 <= s <= students:
            print(f"Marks of Student {s} :", marks[s-1])
        else:
            print("Invalid student number!")

 
    elif choice == 2:
        sub = int(input("Enter subject number: "))
        if 1 <= sub <= subjects:
            print(f"Marks in Subject {sub} :", marks[:, sub-1])
        else:
            print("Invalid subject number!")


    elif choice == 3:
        s = int(input("Enter student number: "))
        sub = int(input("Enter subject number: "))
        new_marks = int(input("Enter new marks: "))
        if 1 <= s <= students and 1 <= sub <= subjects:
            marks[s-1][sub-1] = new_marks
            print("Updated Marks:\n", marks)
        else:
            print("Invalid student or subject number!")

    elif choice == 4:
        pass_fail = marks >= 40
        pass_fail1=marks<=40
        print(f"pass {pass_fail}")
        print(f"Fail {pass_fail1}")


    elif choice == 5:
        for i in range(students):
            total = marks[i].sum()
            avg = total / subjects
            print(f"Student {i+1} -> Total: {total}, Average: {avg:.2f}")


    elif choice == 6:
        for j in range(subjects):
            highest = marks[:, j].max()
            lowest = marks[:, j].min()
            print(f"Subject {j+1} -> Highest: {highest}, Lowest: {lowest}")

    elif choice == 7:
        total_marks = marks.sum()
        avg_marks = total_marks / (students * subjects)
        highest = marks.max()
        lowest = marks.min()
        print(f"Class Total Marks: {total_marks}")
        print(f"Class Average Marks: {avg_marks:.1f}")
        print(f"Highest Marks in Class: {highest}")
        print(f"Lowest Marks in Class: {lowest}")


    elif choice == 8:
        print("Exiting...")
        break

    else:
        print("Invalid choice! Try again.")
