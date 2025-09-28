import sqlite3
connec= sqlite3.connect('file.db')
c=connec.cursor()
c.execute('create table if nit exists users id integers primary key name text age integer')

def create_user(name, age):
    with connec:
        c.execute("insert into users values", (name, age)) #create operation by inserting data into the database
        
def get_users():
    c.execute("select from users")
    return c.fetchall() #reading data is crutial for displaying it to users or for further processing 
        
def update(user_id, new_age):
    with connec:
        c.execute("update users set age", (new_age,user_id))
def delete():
    with connec:
        c.execute("delete user from where", (user_id,))