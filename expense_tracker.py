import tkinter as tk
from tkinter import messagebox
import sqlite3
import matplotlib.pyplot as plt
from datetime import datetime

# ---------------- DATABASE SETUP ----------------
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    category TEXT,
    date TEXT
)
""")
conn.commit()

# ---------------- FUNCTIONS ----------------
def add_expense():
    amount = entry_amount.get()
    category = entry_category.get()

    if amount == "" or category == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    date = datetime.now().strftime("%Y-%m-%d")

    cursor.execute("INSERT INTO expenses (amount, category, date) VALUES (?, ?, ?)",
                   (amount, category, date))
    conn.commit()

    messagebox.showinfo("Success", "Expense Added Successfully!")

    entry_amount.delete(0, tk.END)
    entry_category.delete(0, tk.END)

    show_expenses()


def show_expenses():
    listbox.delete(0, tk.END)
    cursor.execute("SELECT * FROM expenses")
    records = cursor.fetchall()

    for record in records:
        listbox.insert(tk.END, f"{record[3]} | ₹{record[1]} | {record[2]}")


def show_graph():
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    data = cursor.fetchall()

    if not data:
        messagebox.showerror("Error", "No Data Found!")
        return

    categories = [row[0] for row in data]
    amounts = [row[1] for row in data]

    plt.figure()
    plt.bar(categories, amounts)
    plt.xlabel("Category")
    plt.ylabel("Total Amount")
    plt.title("Expense Analysis")
    plt.show()


# ---------------- GUI ----------------
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("500x500")

tk.Label(root, text="Expense Tracker", font=("Arial", 18)).pack(pady=10)

tk.Label(root, text="Amount").pack()
entry_amount = tk.Entry(root)
entry_amount.pack()

tk.Label(root, text="Category").pack()
entry_category = tk.Entry(root)
entry_category.pack()

tk.Button(root, text="Add Expense", command=add_expense).pack(pady=5)
tk.Button(root, text="Show Graph", command=show_graph).pack(pady=5)

listbox = tk.Listbox(root, width=60)
listbox.pack(pady=10)

show_expenses()

root.mainloop()