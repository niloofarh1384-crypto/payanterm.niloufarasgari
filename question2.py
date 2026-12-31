try:
    students = [
        "Ali:Present\n",
        "Maryam:Absent\n",
        "Reza:Present\n",
        "Sara:Present\n"
    ]

    with open("attendance.txt", "w", encoding="utf-8") as file:
        file.writelines(students)

    with open("attendance.txt", "r", encoding="utf-8") as file:
        content = file.read()

    student_count = len(content.splitlines())

    print("File Content:")
    print(content)

    print("Number of Students:", student_count)

except OSError as error:
    print("File Error:", error)

    ##niloufarasgari