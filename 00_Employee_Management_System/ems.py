from customtkinter import *
from PIL import Image
from tkinter import ttk, messagebox
import database

# ================= FUNCTIONS =================

def block_treeview_resize(event):
    if tree.identify_region(event.x, event.y) == "separator":
        return "break"

def delete_all():
    if messagebox.askyesno('Confirm', 'Do you really want to delete all the records?'):
        database.deleteall_records()
        treeview_data()
        clear()
        messagebox.showinfo('Success', 'All records deleted')

def show_all():
    treeview_data()
    searchEntry.delete(0, END)
    searchBox.set('Search By')

def search_employee():
    if searchEntry.get() == '':
        messagebox.showerror('Error', 'Enter value to search')
    elif searchBox.get() == 'Search By':
        messagebox.showerror('Error', 'Please select an option')
    else:
        tree.delete(*tree.get_children())
        for emp in database.search(searchBox.get(), searchEntry.get()):
            tree.insert('', END, values=emp)

def delete_employee():
    selected = tree.selection()
    if not selected:
        messagebox.showerror('Error', 'Select data to delete')
    else:
        emp_id = tree.item(selected[0])['values'][0]
        database.delete(emp_id)
        treeview_data()
        clear()
        messagebox.showinfo('Success', 'Employee deleted')

def update_employee():
    if not tree.selection():
        messagebox.showerror('Error', 'Select data to update')
    else:
        database.update(
            idEntry.get(), nameEntry.get(), phoneEntry.get(),
            roleBox.get(), genderBox.get(), salaryEntry.get()
        )
        treeview_data()
        clear()
        messagebox.showinfo('Success', 'Employee updated')

def selection(event):
    if tree.selection():
        row = tree.item(tree.selection()[0])['values']
        clear()
        idEntry.insert(0, row[0])
        nameEntry.insert(0, row[1])
        phoneEntry.insert(0, row[2])
        roleBox.set(row[3])
        genderBox.set(row[4])
        salaryEntry.insert(0, row[5])

def clear(remove=False):
    if remove:
        for i in tree.selection():
            tree.selection_remove(i)
    idEntry.delete(0, END)
    nameEntry.delete(0, END)
    phoneEntry.delete(0, END)
    salaryEntry.delete(0, END)
    roleBox.set('Web Developer')
    genderBox.set('Male')

def treeview_data():
    tree.delete(*tree.get_children())
    for emp in database.fetch_employees():
        tree.insert('', END, values=emp)

def add_employee():
    if not all([idEntry.get(), nameEntry.get(), phoneEntry.get(), salaryEntry.get()]):
        messagebox.showerror('Error', 'All fields are required')
    elif database.id_exists(idEntry.get()):
        messagebox.showerror('Error', 'Id already exists')
    elif not idEntry.get().startswith('EMP'):
        messagebox.showerror('Error', 'Use EMP format')
    elif not phoneEntry.get().isdigit() or not salaryEntry.get().isdigit():
        messagebox.showerror('Error', 'Phone & Salary must be numeric')
    else:
        database.insert(
            idEntry.get(), nameEntry.get(), phoneEntry.get(),
            roleBox.get(), genderBox.get(), salaryEntry.get()
        )
        treeview_data()
        clear()
        messagebox.showinfo('Success', 'Employee added')

# ================= GUI =================

window = CTk()
window.geometry('930x580+100+100')
window.resizable(False, False)
window.title('Employee Management System')
window.configure(fg_color='#161C30')

# Allow content area to expand
window.grid_rowconfigure(1, weight=1)
window.grid_columnconfigure(1, weight=1)

logo = CTkImage(Image.open(r'00_Employee_Management_System\bg.jpg'), size=(930, 158))
CTkLabel(window, image=logo, text='').grid(row=0, column=0, columnspan=2)

# ---------- LEFT FRAME ----------
leftFrame = CTkFrame(window, fg_color='#161C30')
leftFrame.grid(row=1, column=0, sticky='n')

labels = ['Id', 'Name', 'Phone', 'Role', 'Gender', 'Salary']
for i, txt in enumerate(labels):
    CTkLabel(leftFrame, text=txt, font=('arial', 18, 'bold'), text_color='white')\
        .grid(row=i, column=0, padx=20, pady=15, sticky='w')

idEntry = CTkEntry(leftFrame, width=180); idEntry.grid(row=0, column=1)
nameEntry = CTkEntry(leftFrame, width=180); nameEntry.grid(row=1, column=1)
phoneEntry = CTkEntry(leftFrame, width=180); phoneEntry.grid(row=2, column=1)

roleBox = CTkComboBox(leftFrame, values=[
    'Web Developer','Cloud Architect','Technical Writer',
    'Network Engineer','DevOps Engineer','Data Scientist',
    'Business Analyst','IT Consultant','UX/UI Designer'
], width=180, state='readonly')
roleBox.grid(row=3, column=1)
roleBox.set('Web Developer')

genderBox = CTkComboBox(leftFrame, values=['Male','Female'], width=180, state='readonly')
genderBox.grid(row=4, column=1)
genderBox.set('Male')

salaryEntry = CTkEntry(leftFrame, width=180)
salaryEntry.grid(row=5, column=1)

# ---------- RIGHT FRAME ----------
rightFrame = CTkFrame(window)
rightFrame.grid(row=1, column=1, sticky='nsew', padx=10, pady=5)
rightFrame.grid_rowconfigure(1, weight=1)
rightFrame.grid_columnconfigure(0, weight=1)

# ---- SEARCH BAR (FIXED SPACING & ALIGNMENT) ----

rightFrame.grid_columnconfigure(0, weight=0)
rightFrame.grid_columnconfigure(1, weight=1)
rightFrame.grid_columnconfigure(2, weight=0)
rightFrame.grid_columnconfigure(3, weight=0)

searchBox = CTkComboBox(
    rightFrame,
    values=labels,
    state='readonly',
    width=140
)
searchBox.grid(row=0, column=0, padx=(10, 6), pady=10, sticky='w')
searchBox.set('Search By')

searchEntry = CTkEntry(rightFrame)
searchEntry.grid(row=0, column=1, padx=6, pady=10, sticky='ew')

CTkButton(
    rightFrame,
    text='Search',
    width=110,
    command=search_employee
).grid(row=0, column=2, padx=(6, 6), pady=10)

CTkButton(
    rightFrame,
    text='Show All',
    width=110,
    command=show_all
).grid(row=0, column=3, padx=(6, 15), pady=10)


tree = ttk.Treeview(
    rightFrame,
    columns=('Id','Name','Phone','Role','Gender','Salary'),
    show='headings'
)
tree.grid(row=1, column=0, columnspan=4, sticky='nsew', pady=5)

for col, w in zip(tree['columns'], [80,140,140,170,90,120]):
    tree.heading(col, text=col)
    tree.column(col, width=w, anchor='center')

# Scrollbars
vs = ttk.Scrollbar(rightFrame, orient=VERTICAL, command=tree.yview)
vs.grid(row=1, column=4, sticky='ns')
hs = ttk.Scrollbar(rightFrame, orient=HORIZONTAL, command=tree.xview)
hs.grid(row=2, column=0, columnspan=4, sticky='ew', pady=(4,6))

tree.configure(yscrollcommand=vs.set, xscrollcommand=hs.set)

tree.bind("<Button-1>", block_treeview_resize)
tree.bind('<<TreeviewSelect>>', selection)

# ---------- BUTTONS ----------
btnFrame = CTkFrame(window, fg_color='#161C30')
btnFrame.grid(row=2, column=0, columnspan=2, pady=10)

buttons = [
    ('New Employee', lambda: clear(True)),
    ('Add Employee', add_employee),
    ('Update Employee', update_employee),
    ('Delete Employee', delete_employee),
    ('Delete All', delete_all)
]

for i, (txt, cmd) in enumerate(buttons):
    CTkButton(btnFrame, text=txt, width=160, command=cmd)\
        .grid(row=0, column=i, padx=5)

treeview_data()
window.mainloop()
