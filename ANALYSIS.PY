import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "root@1234",
    database  = "DB"
)
cursor = conn.cursor()

def add_student():
    roll = int(input("Enter Roll No: "))
    name = input("Enter Name: ")
    dept = input("Enter Department: ")

    query = "INSERT INTO Students VALUES (%s,%s,%s)"
    cursor.execute(query, (roll, name, dept))
    conn.commit()

    print("Student Added Successfully!")

def view_students():
    cursor.execute("SELECT * FROM Students")

    data = cursor.fetchall()

    print("\nStudents List")
    for row in data:
        print(row)

def read_mark(subject):
    while True:
        try:
            val = int(input(f"{subject} Marks (0-100): "))
        except ValueError:
            print("Please enter a valid integer between 0 and 100.")
            continue
        if 0 <= val <= 100:
            return val
        print("Marks must be between 0 and 100. Please try again.")


def enter_marks():
    roll = int(input("Enter Roll No: "))
    python_marks = read_mark("Python")
    sql_marks = read_mark("SQL")
    ml_marks = read_mark("ML")

    query = "INSERT INTO Marks VALUES (%s,%s,%s,%s)"
    cursor.execute(query, (roll, python_marks, sql_marks, ml_marks))
    conn.commit()

    print("Marks Added Successfully!")


def update_marks():
    roll = int(input("Enter Roll No to update: "))
    python_marks = read_mark("Python")
    sql_marks = read_mark("SQL")
    ml_marks = read_mark("ML")

    query = "UPDATE Marks SET Python=%s, SQL_Marks=%s, ML=%s WHERE Roll_No=%s"
    cursor.execute(query, (python_marks, sql_marks, ml_marks, roll))
    conn.commit()

    if cursor.rowcount == 0:
        print(f"No marks record found for Roll No {roll}.")
    else:
        print(f"Marks updated successfully for Roll No {roll}.")


# LOAD DATA USING JOIN

def load_data():

    query = """
    SELECT
    s.Roll_No,
    s.Name,
    s.Department,
    m.Python,
    m.SQL_Marks,
    m.ML
    FROM Students s
    INNER JOIN Marks m
    ON s.Roll_No = m.Roll_No
    """

    df = pd.read_sql(query, conn)

    df["Percentage"] = (
        df["Python"] +
        df["SQL_Marks"] +
        df["ML"]
    ) / 3

    return df

# =========================
# DISPLAY RESULT
# =========================

def display_result():

    df = load_data()
    print(df)

# =========================
# TOPPER
# =========================

def topper():

    df = load_data()

    top = df.loc[df["Percentage"].idxmax()]

    print("\nTopper")
    print(top)


# SUBJECT AVERAGE

def subject_average():

    df = load_data()

    print("\nSubject Average")
    print(df[["Python", "SQL_Marks", "ML"]].mean())


# DEPARTMENT AVERAGE

def department_average():

    df = load_data()

    print("\nDepartment Average")
    print(df.groupby("Department")["Percentage"].mean())


# PASS FAIL LIST

def pass_fail():

    df = load_data()

    df["Result"] = df["Percentage"].apply(
        lambda x: "Pass" if x >= 33 else "Fail"
    )

    print(df[["Name", "Percentage", "Result"]])


# SORT BY PERCENTAGE

def sort_percentage():

    df = load_data()

    print(
        df.sort_values(
            by="Percentage",
            ascending=False
        )
    )


# TOP 3 STUDENTS

def top_three():

    df = load_data()

    print(
        df.nlargest(
            3,
            "Percentage"
        )
    )


# BAR CHART

def bar_chart():

    df = load_data()

    plt.figure(figsize=(8,5))
    plt.bar(df["Name"], df["Percentage"])
    plt.title("Student Percentage")
    plt.xlabel("Students")
    plt.ylabel("Percentage")
    plt.show()



# Pie Chart
def pie_chart():

    df = load_data()

    df["Result"] = df["Percentage"].apply(
        lambda x: "Pass" if x >= 33 else "Fail"
    )

    result_count = df["Result"].value_counts()

    plt.figure(figsize=(6,6))

    plt.pie(
        result_count,
        labels=result_count.index,
        autopct="%1.1f%%"
    )

    plt.title("Pass vs Fail Students")

    plt.show()

# MENU

while True:

    print("\n===== STUDENT RESULT ANALYSIS SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Enter Marks")
    print("4. Display Result")
    print("5. Find Topper")
    print("6. Subject Average")
    print("7. Department Average")
    print("8. Pass/Fail List")
    print("9. Sort By Percentage")
    print("10. Top 3 Students")
    print("11. Bar Chart")
    print("12. Pie Chart")
    print("13. Update Marks")
    print("14. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        add_student()

    elif choice == 2:
        view_students()

    elif choice == 3:
        enter_marks()

    elif choice == 4:
        display_result()

    elif choice == 5:
        topper()

    elif choice == 6:
        subject_average()

    elif choice == 7:
        department_average()

    elif choice == 8:
        pass_fail()

    elif choice == 9:
        sort_percentage()

    elif choice == 10:
        top_three()

    elif choice == 11:
        bar_chart()

    elif choice == 12:
        pie_chart()

    elif choice == 13:
        update_marks()

    elif choice == 14:
        print("Thank You")
        break

    else:
        print("Invalid Choice")




