def students(file="students.txt"):
    students=[]
    with open(file,"r") as file:
        for line in file:
            name, marks= line.strip().split(",")
            students.append((name,int(marks)))

    students.sort(key=lambda x: x[1], reverse=True)
    top=students[:3]
    average=sum(m for _, m in students) / len(students)

    print("Top 3 Students:", ",".join(f"{n}({m})" for n, m in top))
    print("Average Marks", average)

students()