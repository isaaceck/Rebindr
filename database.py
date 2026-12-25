import sqlite3


def initdb():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS bibles (
                sn integer,
                customer text,
                cover text,
                liner text,
                deadline text,
                status text,
                notes text
            )''')
    conn.commit()
    conn.close()

def add_bible(customer, cover, liner, deadline, notes):
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''INSERT INTO bibles (sn, customer, cover, liner, deadline, status, notes)
    VALUES(NULL,?,?,?,?,NULL,?)''', (customer, cover, liner, deadline, notes))
    conn.commit()
    conn.close()

def search_name(customer):
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''SELECT * FROM bibles WHERE customer = ?''', (customer,))
    result = c.fetchone()
    conn.close()
    return list(result)

def search_status(status):
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''SELECT * FROM bibles WHERE status = ?''', (status))
    result = c.fetchall()
    conn.close()
    return result

def search_sn(sn):
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''SELECT * FROM bibles WHERE sn = ?''', (sn))
    result = c.fetchall()
    conn.close()
    return result
