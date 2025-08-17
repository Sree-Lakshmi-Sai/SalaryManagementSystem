import mysql.connector
class Database:
    def __init__(self):
        pass
    def connect(self):
        self.con = mysql.connector.connect(
            host = "localhost",
            user="root",
            password="Sree@654321",
            database = "Salary_db"
        )
        self.cur=self.con.cursor()
    def insert(self,emp_id,name,salary):
        self.connect()
        self.cur.execute("INSERT INTO salaries VALUES(%s,%s,%s)",(emp_id,name,salary))
        self.con.commit()
        self.cur.close()
        self.con.close()
        print("Salary record added successfully....")
    def delete(self,emp_id):
        self.connect()
        self.cur.execute("DELETE FROM salaries where emp_id=%s",(emp_id,))
        self.con.commit()
        self.cur.close()
        self.con.close()
        print("Salary record deleted successfully....")
                         

    def display(self):
        self.connect()
        self.cur.execute("select * from salaries")
        data = self.cur.fetchall()
        for row in data:
            print(row)
        self.con.commit()
        self.cur.close()
        self.con.close()

    def update(self, emp_id, salary):
        self.connect()
        self.cur.execute("UPDATE salaries SET salary=%s WHERE emp_id=%s",( salary,emp_id))
        self.con.commit()
        self.cur.close()
        self.con.close()
        print("Salary record updated successfully.")



    


