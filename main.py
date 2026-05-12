from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from typing import List,Optional

app=FastAPI()


class Student(BaseModel):
    name: str
    age: int

class Marks(BaseModel):
    marks_list: List[int]

students=[]

@app.post("/students")
def create_student(student: Student):
    student_data=student.dict()
    student_id=len(students)
    students.append(
        {
            "id": student_id,
            "name": student_data["name"],
            "age": student_data["age"],
            "marks": [],
            "percentage": 0.0,
            "rank": 0
        }
    )
    return {
        "message": "Student created successfully",
        "student_id": student_id
    }

@app.post("/students/{student_id}/marks")
def add_marks(student_id: int, marks: Marks):
    if student_id>=len(students):
        return {"Error": "Student not found"}
    students[student_id]["marks"]=marks.marks_list
    total_marks=sum(marks.marks_list)
    percentage=total_marks/len(marks.marks_list)
    students[student_id]["percentage"]=percentage
    return {
        "message": "Marks added successfully",
        "student_id": student_id,
        "total_marks": total_marks,
        "percentage": percentage
    }

@app.get("/ranks")
def get_ranks():
    # Sort students by percentage in descending order
    sorted_students = sorted(students, key=lambda x: x["percentage"], reverse=True)
    # Assign ranks
    for i, student in enumerate(sorted_students):
        student["rank"] = i + 1
    return {
        "message": "Ranks retrieved successfully",
        "students": sorted_students
    }

@app.delete("/students/{student_id}/del")
def delete_student(student_id: int):
    if student_id>=len(students):
        return {"Error": "Student not found"}
    deleted_student=students.pop(student_id)
    return {
        "message": "Student deleted successfully",
        "data": deleted_student
    }
