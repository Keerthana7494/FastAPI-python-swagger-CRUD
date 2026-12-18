from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app = FastAPI()

students =[
  {"id":1,"name":"Arun","course":"Python"},
  {"id":2,"name":"Priya","course":"Java"}
 ]

class Student(BaseModel):
    name:str
    course:str

@app.get("/students")
def get_students():
    return students    

@app.get("/students/{student_id}")
def get_student(student_id: int):

    for student in students:
        if student["id"] == student_id:
            return student
    raise HTTPException(status_code=404,detail="Student not found")
    
@app.post("/students")
def add_student(student: Student):

    new_student={
        "id":max([s["id"] for s in students],default=0)+1,
        "name":student.name,
        "course":student.course
    }

    students.append(new_student)
    return new_student

@app.put("/students/{student_id}")
def update_student(student_id:int,student:Student):
    for s in students:
        if s["id"]==student_id:
            s["name"]=student.name
            s["course"]=student.course
            return s
    raise HTTPException(status_code=404,detail="Student not found")

@app.delete("/students/{student_id}")
def delete_student(student_id:int):
    for student in students:
        if student["id"]==student_id:
            students.remove(student)
            return {"message":"student deleted successfully"}

    raise HTTPException(status_code=404,datail="Student nort found")   
