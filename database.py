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