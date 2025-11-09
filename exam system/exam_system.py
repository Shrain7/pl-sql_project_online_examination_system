import sqlite3
from tkinter import *
from tkinter import ttk, messagebox

# ================= DATABASE SETUP =================
conn = sqlite3.connect("exam.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS exams (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_name TEXT NOT NULL,
    course TEXT,
    exam_date TEXT,
    marks REAL
)
""")
conn.commit()


# ================= FUNCTIONS =================
def add_record():
    name = entry_name.get()
    course = entry_course.get()
    marks = entry_marks.get()
    date = entry_date.get()

    if not name or not course or not date or not marks:
        messagebox.showerror("Error", "Fill all fields!")
        return

    conn = sqlite3.connect("exam.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO exams (student_name, course, exam_date, marks) VALUES (?, ?, ?, ?)",
                   (name, course, date, marks))
    conn.commit()
    conn.close()
    messagebox.showinfo("Success", "Record Added Successfully!")
    display_records()
    clear_entries()


def delete_record():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Warning", "Select a record to delete!")
        return

    record_id = tree.item(selected)["values"][0]
    conn = sqlite3.connect("exam.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM exams WHERE id=?", (record_id,))
    conn.commit()
    conn.close()
    messagebox.showinfo("Deleted", "Record Deleted Successfully!")
    display_records()


def update_record():
    selected = tree.selection()
    if not selected:
        messagebox.showerror("Error", "Select record to update!")
        return

    record_id = tree.item(selected)["values"][0]
    name = entry_name.get()
    course = entry_course.get()
    marks = entry_marks.get()
    date = entry_date.get()

    conn = sqlite3.connect("exam.db")
    cursor = conn.cursor()
    cursor.execute("""UPDATE exams
                      SET student_name=?, course=?, exam_date=?, marks=?
                      WHERE id=?""",
                   (name, course, date, marks, record_id))
    conn.commit()
    conn.close()
    messagebox.showinfo("Updated", f"Record ID {record_id} Updated!")
    display_records()
    clear_entries()


def search_record():
    sid = entry_search.get()
    conn = sqlite3.connect("exam.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM exams WHERE id=?", (sid,))
    record = cursor.fetchone()
    conn.close()

    for row in tree.get_children():
        tree.delete(row)

    if record:
        tree.insert("", END, values=record)
    else:
        messagebox.showerror("Error", "No record found!")


def display_records():
    for row in tree.get_children():
        tree.delete(row)

    conn = sqlite3.connect("exam.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM exams")
    for record in cursor.fetchall():
        tree.insert("", END, values=record)
    conn.close()


def select_row(event):
    selected = tree.focus()
    if not selected:
        return
    data = tree.item(selected)["values"]

    entry_name.delete(0, END)
    entry_course.delete(0, END)
    entry_date.delete(0, END)
    entry_marks.delete(0, END)

    entry_name.insert(0, data[1])
    entry_course.insert(0, data[2])
    entry_date.insert(0, data[3])
    entry_marks.insert(0, data[4])


def clear_entries():
    entry_name.delete(0, END)
    entry_course.delete(0, END)
    entry_date.delete(0, END)
    entry_marks.delete(0, END)
    entry_search.delete(0, END)


# ================= GUI SETUP =================
root = Tk()
root.title(" ONLINE EXAMINATION MANAGEMENT SYSTEM ")
root.geometry("1080x720")
root.config(bg="#dbecf6")

# Header
header = Label(root, text="ONLINE EXAMINATION MANAGEMENT SYSTEM", 
               bg="#023047", fg="white", font=("Times New Roman", 24, "bold"))
header.pack(fill=X)

# Search Area
search_frame = Frame(root, bg="#8ecae6", pady=10)
search_frame.pack(fill=X)

Label(search_frame, text="Search Student ID:", bg="#8ecae6",
      font=("Arial", 12, "bold")).pack(side=LEFT, padx=10)

entry_search = Entry(search_frame, width=20, font=("Arial", 11))
entry_search.pack(side=LEFT)

Button(search_frame, text="Search", command=search_record,
       bg="#fb8500", fg="white", font=("Arial", 10, "bold")).pack(side=LEFT, padx=10)

Button(search_frame, text="Show All", command=display_records,
       bg="#219ebc", fg="white", font=("Arial", 10, "bold")).pack(side=LEFT, padx=5)

# Form Section
form_frame = Frame(root, bg="#dbecf6")
form_frame.pack(pady=10)

Label(form_frame, text="Student Name:", bg="#dbecf6").grid(row=0, column=0, padx=10, pady=5)
entry_name = Entry(form_frame)
entry_name.grid(row=0, column=1, padx=10, pady=5)

Label(form_frame, text="Course:", bg="#dbecf6").grid(row=1, column=0, padx=10, pady=5)
entry_course = Entry(form_frame)
entry_course.grid(row=1, column=1, padx=10, pady=5)

Label(form_frame, text="Exam Date:", bg="#dbecf6").grid(row=2, column=0, padx=10, pady=5)
entry_date = Entry(form_frame)
entry_date.grid(row=2, column=1, padx=10, pady=5)

Label(form_frame, text="Marks:", bg="#dbecf6").grid(row=3, column=0, padx=10, pady=5)
entry_marks = Entry(form_frame)
entry_marks.grid(row=3, column=1, padx=10, pady=5)

# Buttons
button_frame = Frame(root, bg="#dbecf6")
button_frame.pack()

Button(button_frame, text="Add", command=add_record,
       bg="#2a9d8f", fg="white", width=12).grid(row=0, column=0, padx=10, pady=10)

Button(button_frame, text="Update", command=update_record,
       bg="#ffb703", width=12).grid(row=0, column=1, padx=10, pady=10)

Button(button_frame, text="Delete", command=delete_record,
       bg="#d62828", fg="white", width=12).grid(row=0, column=2, padx=10, pady=10)

Button(button_frame, text="Clear", command=clear_entries,
       bg="#457b9d", fg="white", width=12).grid(row=0, column=3, padx=10, pady=10)

# Table Section
tree_frame = Frame(root)
tree_frame.pack(pady=20)

columns = ("ID", "Student Name", "Course", "Exam Date", "Marks")
tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=12)
tree.pack()

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor=CENTER, width=180)

tree.bind("<ButtonRelease-1>", select_row)

display_records()

# Footer
footer = Label(root, text="Developed by: Your Name | MCA Project 📝",
               bg="#023047", fg="white", font=("Arial", 10))
footer.pack(fill=X, side=BOTTOM)

root.mainloop()
