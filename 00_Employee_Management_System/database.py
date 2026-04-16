import mysql.connector
from tkinter import messagebox

def connect_database():
    global mycursor, conn
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='root@123'
        )
        mycursor = conn.cursor()
    except mysql.connector.Error:
        messagebox.showerror(
            'Error',
            'Something went wrong. Please open MySQL app before running again'
        )
        return

    mycursor.execute('CREATE DATABASE IF NOT EXISTS employee_data')
    mycursor.execute('USE employee_data')
    mycursor.execute('''
        CREATE TABLE IF NOT EXISTS data (
            Id VARCHAR(20),
            Name VARCHAR(50),
            Phone VARCHAR(15),
            Role VARCHAR(50),
            Gender VARCHAR(20),
            Salary DECIMAL(10,2)
        )
    ''')

def insert(id, name, phone, role, gender, salary):
    mycursor.execute(
        'INSERT INTO data VALUES (%s,%s,%s,%s,%s,%s)',
        (id, name, phone, role, gender, salary)
    )
    conn.commit()

def id_exists(id):
    mycursor.execute('SELECT COUNT(*) FROM data WHERE Id=%s', (id,))
    result = mycursor.fetchone()
    return result[0] > 0

def fetch_employees():
    mycursor.execute('SELECT * FROM data')
    return mycursor.fetchall()

def update(id, new_name, new_phone, new_role, new_gender, new_salary):
    mycursor.execute(
        '''
        UPDATE data
        SET Name=%s, Phone=%s, Role=%s, Gender=%s, Salary=%s
        WHERE Id=%s
        ''',
        (new_name, new_phone, new_role, new_gender, new_salary, id)
    )
    conn.commit()

def delete(id):
    mycursor.execute('DELETE FROM data WHERE Id=%s', (id,))
    conn.commit()

def search(option, value):
    mycursor.execute(f'SELECT * FROM data WHERE {option}=%s', (value,))
    return mycursor.fetchall()

def deleteall_records():
    mycursor.execute('TRUNCATE TABLE data')
    conn.commit()

connect_database()
