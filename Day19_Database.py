Create Table 

import pymysql
db = pymysql.connect(
    host="localhost",
    user="root",
    password="root",
    database="#db_name"
)
c=db.cursor()
c.execute("DROP TABLE IF EXISTS EMPLOYEE")
create_table="""CREATE TABLE EMPLOYEE(FIRST_NAME CHAR (20),LAST_NAME CHAR (20),EMP_ID INTEGER(10),
AGE CHAR(3),ADDRESS CHAR(30))"""
c.execute(create_table)
print("Table Created")
db.close()


Insert Value

import pymysql
db = pymysql.connect(host="localhost",user="root",password="root",database="test")
c=db.cursor()
#sql="""INSERT INTO EMPLOYEE(FIRST_NAME,LAST_NAME,EMP_ID,AGE,ADDRESS)
VALUES('name1','name2',25001,22,'Salem')"""
#sql="""INSERT INTO EMPLOYEE(FIRST_NAME,LAST_NAME,EMP_ID,AGE,ADDRESS)
VALUES('name1','name2',25002,22,'Salem')"""
try:
    c.execute(sql)
    db.commit()
    print("Values are inserted")
except:
    db.rollback()
    print("Not inserted")
db.close()


View All Values
import pymysql
db = pymysql.connect(host="localhost",user="root",password="root",database="test")
c=db.cursor()
sql="SELECT * FROM EMPLOYEE"
try:
    c.execute(sql)
    r=c.fetchall()
    print("Results are :")
    for row in r:
        fn=row[0]
        ln=row[1]
        eid=row[2]
        age=row[3]
        addr=row[4]
        print("First Name = {0},\nLast name = {1},\nEmployee id = {2},
\nAge = {3},\nAddress = {4}\n".format(fn,ln,eid,age,addr))
        print()
except:
    print("Error")


Delete Values
import pymysql
db = pymysql.connect(host="localhost",user="root",password="root",database="test")
cursor=db.cursor()
try:
    sql="DELETE FROM EMPLOYEE WHERE EMP_ID = 25004"
    cursor.execute(sql)
    db.commit()
    print("Deleted")
except:
    print("Not Deleted")
    db.rollback()
db.close()


Update a Value

import pymysql
db = pymysql.connect('localhost','root','root','test')
c=db.cursor()
sql = "UPDATE EMPLOYEE SET AGE = AGE-2 WHERE LAST_NAME='%s'"%(‘name2‘)
try:
    c.execute(sql)
    db.commit()
    print("Values are updated")
except:
    db.rollback()
    print("Not updated")
db.close()


