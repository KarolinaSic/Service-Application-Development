import sqlite3
import jwt
import time
from datetime import datetime, timedelta

conn = sqlite3.connect('bank.db')
cursor = conn.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS Users(
    id INT PRIMARY KEY,
    username TEXT,
    account INT,
    password TEXT,
    token TEXT)
    """)

conn.commit()

users = cursor.execute("SELECT * FROM Users")

if (len(users.fetchall()) == 0):
    user = [('1', 'Tanja Milić', '777771', 'pwd1', ''), ('2', 'Marko Markić', '777772', 'pwd2', ''),
            ('3', 'Ana Molić', '777773', 'pwd3', '')]
    cursor.executemany("INSERT INTO Users VALUES (?, ?, ?, ?, ?)", user)
    conn.commit()

provided_account = input('Enter your account number:')
provided_pwd = input('Enter your password:')

data = cursor.execute("SELECT %s FROM Users where %s=? and %s=?"
  % ("username", "account", "password"), (provided_account, provided_pwd))

if (len(data.fetchall()) == 0):
    print('Invalid login.')
else:
    key = 'k87943Lmh7j2'
    encoded = jwt.encode({'account': provided_account, 'exp': datetime.utcnow() + timedelta(seconds=45)}, key, algorithm='HS256')
    
    cursor.execute("UPDATE Users SET %s=? WHERE %s=? AND %s=?" % ("token",
      "account", "password"), (encoded, provided_account, provided_pwd))

    conn.commit()
    
    print('Login successful.')
    print(encoded)

