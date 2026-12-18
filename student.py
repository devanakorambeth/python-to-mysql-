from mysql import connector
from datetime import datetime

class StudentManagementSystem:
    def _init__(self):
        self.connection=connector.connect(
            host="localhost",
            user="root",
            password="Devana@123",
            database="aug_26"
        )
        
        print("data connected successfully")
        
    def get_object(self,id=None):
        try:
            self.cursor=self.connection.cursor()
            query="select * from student where id=%s"
            values=(id,)
            self.cursor.execute(query,values)
            records=self.cursor.fetchone()
            return records()
        except Exception as e:
            print(e)
            
    def post(self,**kwargs):
        try:
            self.cursor=self.connection.cursor()
            query="""
               insert into student(name,age,course,mark)
               values("%s,%s,%s,%s)
               """
            values=[v for v in kwargs.value()]
            self.cursor.execute(query,values)
            self.connection.commit()
            print("data inserted successfully..!")
        except Exception as e:
            print(e)
            
    def get(self):
            self.cursor=self.connection.cursor()
            query="select * from student"
            self.cursor.execute(query)
            records=self.cursor.fetchall()
            return records
        
    def retrieve(self,id=None):
        try:
            self.get_object(id=id)
            if records==None:
                print("data retrieved succesfully...!")
                print(records)
            else:
                print("no students found..") 
        except Exception as e:
            print(e) 
            
    def delete(self,id=None):
        try:
            self.get_object(id=id)
            if records==None:
                query="delete from student where id=%s"
                self.cursor.execute(query,(id,))
                self.connection.commit()
                print("data deleted successfully...!")
            else:
                print("no students found...!")
        except Exception as e:
            print(e)
            
    def put(self,id=None,**kwargs):
        try:
            self.cursor.get_object(id=id)
            if records!=None:
                self.cursor=self.connection.cursor()
                placeholder=""
                for k in kwargs.key():
                    placeholder+=k + "=%s"
                    placeholder=placeholder.strip(",")
                    query=f"update student set{placeholder} where id=%s"
                    values=[v for v in kwargs.value()]
                    values.append(id)
                    self.cursor.execute(query,values)
                    self.connection.commit()
                    print("students updated successfully")
            else:
                print("no students found...!")
        except Exception as e:
            print(e)
                
                
student_instance=StudentManagementSystem()
student_instance.post(name="kaycee",age=20,course="python",mark=85)
#student_instance.get()
student_instance.retrieve(id=1)
student_instance.delete(id=1)
student_instance.put(id=1,name="kaycee",age=20,course="python",mark=85)
                
            
                            