import tkinter as tk
from tkinter import messagebox, simpledialog, scrolledtext
from datetime import datetime
import os

FILE_NAME = "attendance.txt"


# --- Functions ---
def mark_attendance():
    roll = simpledialog.askstring("Input", "Enter Roll No:")
    name = simpledialog.askstring("Input", "Enter Name:")
    status = simpledialog.askstring("Input", "Enter Status (P/A):").upper()

    if not roll or not name or status not in ["P", "A"]:
        messagebox.showerror("Error", "Invalid input!")
        return

    record = f"{datetime.now().date()} | Roll: {roll} | Name: {name} | Status: {status}\n"
    with open(FILE_NAME, "a") as f:
        f.write(record)

    messagebox.showinfo("Success", "Attendance marked!")


def search_attendance():
    roll = simpledialog.askstring("Search", "Enter Roll No:")
    if not os.path.exists(FILE_NAME):
        messagebox.showwarning("Warning", "No records found.")
        return

    results = []
    with open(FILE_NAME, "r") as f:
        for line in f:
            if f"Roll: {roll}" in line:
                results.append(line.strip())

    if results:
        show_output("Search Results", "\n".join(results))
    else:
        messagebox.showinfo("Result", f"No records for Roll {roll}")


def daily_report():
    date = simpledialog.askstring("Report", "Enter Date (YYYY-MM-DD):")
    if not os.path.exists(FILE_NAME):
        messagebox.showwarning("Warning", "No records found.")
        return

    results = []
    with open(FILE_NAME, "r") as f:
        for line in f:
            if line.startswith(date):
                results.append(line.strip())

    if results:
        show_output(f"Attendance Report for {date}", "\n".join(results))
    else:
        messagebox.showinfo("Result", "No records for this date.")


def percentage_report():
    if not os.path.exists(FILE_NAME):
        messagebox.showwarning("Warning", "No records found.")
        return

    attendance_map = {}
    with open(FILE_NAME, "r") as f:
        for line in f:
            parts = line.split("|")
            roll = parts[1].split(":")[1].strip()
            status = parts[3].split(":")[1].strip()

            if roll not in attendance_map:
                attendance_map[roll] = [0, 0]  # [total, present]
            attendance_map[roll][0] += 1
            if status == "P":
                attendance_map[roll][1] += 1

    report_lines = []
    for roll, (total, present) in attendance_map.items():
        percentage = (present / total) * 100
        report_lines.append(f"Roll: {roll} | Total: {total} | Present: {present} | Percentage: {percentage:.2f}%")

    show_output("Attendance Percentage Report", "\n".join(report_lines))

def defaulter_list():
    if not os.path.exists(FILE_NAME):
        messagebox.showwarning("Warning", "No records found.")
        return

    attendance_map = {}
    name_map = {}

    with open(FILE_NAME, "r") as f:
        for line in f:
            parts = line.split("|")
            roll = parts[1].split(":")[1].strip()
            name = parts[2].split(":")[1].strip()
            status = parts[3].split(":")[1].strip()

            if roll not in attendance_map:
                attendance_map[roll] = [0, 0]  # [total, present]
                name_map[roll] = name

            attendance_map[roll][0] += 1
            if status == "P":
                attendance_map[roll][1] += 1

    output_window = tk.Toplevel(root)
    output_window.title("Defaulter List (<75%)")
    text_area = scrolledtext.ScrolledText(output_window, wrap=tk.WORD, width=60, height=20)
    text_area.pack(padx=10, pady=10)

    found = False
    for roll, (total, present) in attendance_map.items():
        percentage = (present / total) * 100
        name = name_map[roll]
        line_prefix = f"Roll: {roll} | Name: "
        line_suffix = f" | Attendance: {percentage:.2f}%\n"

        if percentage < 75:
            # insert prefix normally
            text_area.insert(tk.END, line_prefix)
            # insert NAME in red bold
            text_area.insert(tk.END, name, "defaulter")
            # insert suffix normally
            text_area.insert(tk.END, line_suffix)
            found = True
        else:
            text_area.insert(tk.END, line_prefix + name + line_suffix)

    if not found:
        text_area.insert(tk.END, "No defaulters found.")

    # Configure tag style
    text_area.tag_config("defaulter", foreground="red", font=("Arial", 10, "bold"))
    text_area.config(state="disabled")



def show_output(title, content):
    output_window = tk.Toplevel(root)
    output_window.title(title)
    text_area = scrolledtext.ScrolledText(output_window, wrap=tk.WORD, width=60, height=20)
    text_area.insert(tk.END, content)
    text_area.config(state="disabled")
    text_area.pack(padx=10, pady=10)


# --- GUI Setup ---
root = tk.Tk()
root.title("Attendance Tracker")
root.geometry("400x400")

label = tk.Label(root, text="Attendance Tracker", font=("Arial", 18, "bold"))
label.pack(pady=20)

btn1 = tk.Button(root, text="Mark Attendance", width=25, command=mark_attendance)
btn2 = tk.Button(root, text="Search Attendance", width=25, command=search_attendance)
btn3 = tk.Button(root, text="Daily Report", width=25, command=daily_report)
btn4 = tk.Button(root, text="Percentage Report", width=25, command=percentage_report)
btn5 = tk.Button(root, text="Defaulter List", width=25, command=defaulter_list)
btn6 = tk.Button(root, text="Exit", width=25, command=root.quit)

btn1.pack(pady=5)
btn2.pack(pady=5)
btn3.pack(pady=5)
btn4.pack(pady=5)
btn5.pack(pady=5)
btn6.pack(pady=5)

root.mainloop()
