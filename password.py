import tkinter 
from tkinter import messagebox
import re
root=tkinter.Tk()
root.title("Password Validation")
root.geometry("400x200")
password_label=tkinter.Label(root,text="Enter Password:")
password_label.pack(pady=10)
password=tkinter.Entry(root,show="*")
password.pack(pady=5)
def validate_password():
    password_entry = password.get()
    if len(password_entry) < 8:
        messagebox.showerror("Error", "Password must be at least 8 characters long.")
        return
    if not re.search(r'[A-Z]', password_entry):
        messagebox.showerror("Error", "Password must contain at least one uppercase letter.")
        return
    if not re.search(r'[a-z]', password_entry):
        messagebox.showerror("Error", "Password must contain at least one lowercase letter.")
        return
    if not re.search(r'[0-9]', password_entry):
        messagebox.showerror("Error", "Password must contain at least one digit.")
        return
    if not re.search(r'[#$@!%&*?]', password_entry):
        messagebox.showerror("Error", "Password must contain at least one special character (#, $, @, !, %, &, *, ?).")
        return
    if re.search(r'\s', password_entry):
        messagebox.showerror("Error", "Password must not contain any whitespace.")
        return
    messagebox.showinfo("Success", "Password is valid!")
    def check_password_strength():
        if len(password_entry)>=12 and re.search(r'[A-Z]', password_entry) and re.search(r'[a-z]', password_entry) and re.search(r'[0-9]', password_entry) and re.search(r'[#$@!%&*?]', password_entry):
            messagebox.showinfo("Password Strength", "Password is Strong.")
        elif len(password_entry)>=8 and re.search(r'[A-Z]', password_entry) and re.search(r'[a-z]', password_entry):
            messagebox.showinfo("Password Strength", "Password is Moderate.")
        else:
            messagebox.showinfo("Password Strength", "Password is Weak.")
    def check_password():
        validate_password()
        check_password_strength()
        result_label=tkinter.Label(root,text="Password is valid!")
        result_label.pack(pady=10)
    window=tk.Tk()
    window.title("Password Validation")
    window.configure(bg="lightblue")

    password_label=tkinter.Label(window,text="Enter Password:")
    password_label.pack(pady=10)
    password=tkinter.Entry(window,show="*")
    password.pack(pady=5)
    submit_button=tkinter.Button(window,text="Submit",command=check_password)
    submit_button.pack(pady=10)
    result_label=tkinter.Label(window,text="1.more thaan 8 character." \
    "2.at least one uppercase letter." \
    "3.at least one lowercase letter."
    "4.at least one digit."
    "5.at least one special character (#, $, @, !, %, &, *, ?)")
    result_label.pack(pady=10)
root.mainloop()
