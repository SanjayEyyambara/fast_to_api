from fastapi import FastAPI
import MySQLdb
new_emp = FastAPI()     #application
"create databse"
@new_emp.get("/create_db")
def new_db():
    con = MySQLdb.connect(user = 'root',
                          host = 'localhost',
                          password = "Sanjay@2005"
                          )
    sql = "create database if not exists fast_to_sql"
    cursor = con.cursor()
    cursor.execute(sql)
"create table"
@new_emp.get("/create_table")
def table():
    con = MySQLdb.connect(user = 'root',
                          host = ' localhost',
                          database = "fast_t0_sql",
                          password = "Sanjay@2005"
                          )

    sql = '''create table if not exists employee(emp_id int UNIQUE,
    name VARCHAR(50),salary FLOAT)'''
    