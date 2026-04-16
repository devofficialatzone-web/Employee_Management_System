from customtkinter import *
from PIL import Image
from tkinter import messagebox
import os

USER_FILE = "users.txt"

# ---------------- FILE FUNCTIONS ----------------
def user_exists(username):
    if not os.path.exists(USER_FILE):
        return False
    with open(USER_FILE, "r") as f:
        for line in f:
            if line.split(",")[0] == username:
                return True
    return False

def save_user(username, password):
    with open(USER_FILE, "a") as f:
        f.write(f"{username},{password}\n")

def validate_login(username, password):
    if not os.path.exists(USER_FILE):
        return False
    with open(USER_FILE, "r") as f:
        for line in f:
            u, p = line.strip().split(",")
            if u == username and p == password:
                return True
    return False

# ---------------- LOGIC ----------------
def login():
    u = loginUser.get()
    p = loginPass.get()
    if not u or not p:
        messagebox.showerror("Error", "All fields required")
    elif validate_login(u, p):
        messagebox.showinfo("Success", "Login successful")
        root.destroy()
        import ems
    else:
        messagebox.showerror("Error", "Invalid credentials")

def register():
    u = regUser.get()
    p = regPass.get()
    cp = regConfirm.get()
    if not u or not p or not cp:
        messagebox.showerror("Error", "All fields required")
    elif p != cp:
        messagebox.showerror("Error", "Passwords do not match")
    elif user_exists(u):
        messagebox.showerror("Error", "User already exists")
    else:
        save_user(u, p)
        messagebox.showinfo("Success", "Account created successfully")
        show_login()

def show_register():
    global current_widgets, current_index
    loginFrame.place_forget()
    registerFrame.place(relx=0.25, rely=0.5, anchor='center')
    current_widgets = register_widgets
    current_index = 0
    current_widgets[current_index].focus_set()

def show_login():
    global current_widgets, current_index
    registerFrame.place_forget()
    loginFrame.place(relx=0.25, rely=0.5, anchor='center')
    current_widgets = login_widgets
    current_index = 0
    current_widgets[current_index].focus_set()

# ---------------- WINDOW ----------------
root = CTk()
root.geometry("930x480")
root.resizable(False, False)
root.title("Login System")

bg = CTkImage(Image.open(r"00_Employee_Management_System\cover.jpg"), size=(930, 480))
CTkLabel(root, image=bg, text="").place(x=0, y=0)

# ---------------- LOGIN FRAME ----------------
loginFrame = CTkFrame(root, width=320, height=320, fg_color="#FAFAFA", corner_radius=12)
loginFrame.place(relx=0.25, rely=0.5, anchor='center')
loginFrame.pack_propagate(False)

CTkLabel(loginFrame, text="Employee Management System",
         font=("Goudy Old Style", 20, "bold"),
         text_color="dark blue").pack(pady=(20, 25))

loginUser = CTkEntry(loginFrame, placeholder_text="Username", width=220)
loginUser.pack(pady=8)

loginPass = CTkEntry(loginFrame, placeholder_text="Password", show="*", width=220)
loginPass.pack(pady=8)

loginButton = CTkButton(loginFrame, text="Login", width=220, command=login)
loginButton.pack(pady=18)

CTkLabel(loginFrame, text="New user?").pack()
loginRegisterBtn = CTkButton(loginFrame, text="Register Here",
                             fg_color="transparent", text_color="blue",
                             command=show_register)
loginRegisterBtn.pack()

# ---------------- REGISTER FRAME ----------------
registerFrame = CTkFrame(root, width=320, height=360, fg_color="#FAFAFA", corner_radius=12)
registerFrame.pack_propagate(False)

CTkLabel(registerFrame, text="Create Account",
         font=("Goudy Old Style", 20, "bold"),
         text_color="dark blue").pack(pady=(20, 25))

regUser = CTkEntry(registerFrame, placeholder_text="Username", width=220)
regUser.pack(pady=8)

regPass = CTkEntry(registerFrame, placeholder_text="Password", show="*", width=220)
regPass.pack(pady=8)

regConfirm = CTkEntry(registerFrame, placeholder_text="Confirm Password", show="*", width=220)
regConfirm.pack(pady=8)

registerButton = CTkButton(registerFrame, text="Register", width=220, command=register)
registerButton.pack(pady=18)

backToLoginBtn = CTkButton(registerFrame, text="Back to Login",
                           fg_color="gray", width=220,
                           command=show_login)
backToLoginBtn.pack()

# ---------------- WIDGET ARRAYS ----------------
login_widgets = [loginUser, loginPass, loginButton, loginRegisterBtn]
register_widgets = [regUser, regPass, regConfirm, registerButton, backToLoginBtn]

# ---------------- NAVIGATION CONTROL ----------------
current_widgets = login_widgets
current_index = 0

def key_press(event):
    global current_index
    if event.keysym == "Down":
        current_index = (current_index + 1) % len(current_widgets)
        current_widgets[current_index].focus_set()
    elif event.keysym == "Up":
        current_index = (current_index - 1) % len(current_widgets)
        current_widgets[current_index].focus_set()
    elif event.keysym == "Return":
        w = current_widgets[current_index]
        if isinstance(w, CTkButton):
            w.invoke()
        else:
            current_index = (current_index + 1) % len(current_widgets)
            current_widgets[current_index].focus_set()

# Bind all key presses to root
root.bind("<Up>", key_press)
root.bind("<Down>", key_press)
root.bind("<Return>", key_press)

# ---------------- SHOW LOGIN BY DEFAULT ----------------
show_login()
root.mainloop()
