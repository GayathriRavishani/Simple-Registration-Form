
import mysql.connector
import tkinter as tk
from tkinter import messagebox


root = tk.Tk()
root.title("Registration Form")
root.geometry("300x150")
icon= tk.PhotoImage(file="logo.png")
root.iconphoto(False, icon)

lbl_name = tk.Label(root, text="Name")
lbl_age = tk.Label(root, text="Age")
lbl_email = tk.Label(root, text="Email")

txtb_username = tk.Entry(root)
txtb_age = tk.Entry(root)
txtb_email = tk.Entry(root)
def add_user():
    name = str(txtb_username.get())
    age = int(txtb_age.get())
    email = str(txtb_email.get())

    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="test"
        )

        cursor = connection.cursor()
        query = "INSERT INTO biodata (name, age, email) VALUES (%s, %s, %s)"
        cursor.execute(query, (name, age, email))
        connection.commit()
        connection.close()
        messagebox.showinfo("Registration Successful", "Registration Successful")

    except:
        messagebox.showerror("Error", "Error connecting to database")
btn_add = tk.Button(root, text="Add User",command= add_user)

lbl_name.grid(row=0, column=0, padx=5, pady=5)
lbl_age.grid(row=1, column=0, padx=5, pady=5)
lbl_email.grid(row=2, column=0, padx=5, pady=5)

txtb_username.grid(row=0, column=1, padx=5, pady=5)
txtb_age.grid(row=1, column=1, padx=5, pady=5)
txtb_email.grid(row=2, column=1, padx=5, pady=5)


btn_add.grid(row=3, column=1, padx=5, pady=5)

root.mainloop()