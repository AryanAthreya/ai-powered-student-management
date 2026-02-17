from typing import List, Optional
from fastapi import FastAPI, HTTPException
from models import Student,Feedback
from database import students
from nlp_utils import analyze_sentiment,smart_search
app = FastAPI(
    title="Studen Management Api",
    description="AI-Powered Restful API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message":"welcome to student management api"}

#Create Student (post)
@app.post("/students",response_model=Student)
def create_student(student:Student):
    students.append(student)
    return student
#Student->It is a validation class
#student-> It is a request body(JSON) data which we send in post request
@app.get("/students",response_model=List[Student])
def get_student():
    return students

# @app.post("/professor",response_model=Professor)
# def create_professor(prof:Professor):
#     proffesor.append(prof)
#     return prof

# @app.get("/Professor",response_model=List[Professor])
# def get_professor():
#     return proffesor


@app.get("/students/{student_id}",response_model=Student)
def get_student(student_id:int):
    if student_id < 0 or student_id >=len(students):
        raise HTTPException(
            status_code=404,
            detail="student not found"
        )
    return students[student_id]


# @app.get("/professor/{professor_id}",response_model=Professor)
# def get_professor(prof_id:int):
#     if prof_id < 0 or prof_id > len(proffesor):
#         raise HTTPException(
#             status_code=404,
#             detail="Student not found"
#         )
#     return proffesor[prof_id]


#Update Student (PUT)
@app.put("/students/{student_id}")
def update_student(student_id:int,updated_student:Student):
    if student_id < 0 or student_id >= len(students):
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    students[student_id]=updated_student

    return{
        "message":"student updated successfully",
        "data":updated_student
    }


#Delete student (DELETE)
@app.delete("/students/{student_id}")
def delete_student(student_id :int):
    if student_id < 0 or student_id >= len(students):
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    delete_student=students.pop(student_id)

    return{
        "message":"Student deleted successfully",
        "data":delete_student
    }
    
#filter students by course (Query parameter)
@app.get("/filter")#API end point -> /filter?course="string" or None
def filter_students(course: Optional[str]=None):
    if not course:
        return{"message":"Please provide course query parameter"}
    
    filtered=[
        s for s in students
        if s.course.lower()==course.lower()
    ]
    print("Start")
    for s in students:
        print(type(s))

    # [formula(loop_var) for loop_var in sequence]
    return {
        "count":len(filtered),
        "data":filtered
    }



@app.get("/search")
def search_student(name:str):
    result=[
        s for s in students if name.lower() in s.name.lower()
    ]

    if not result:
        raise HTTPException(
            status_code=404,
            detail="No student found with this name"
        )
    
    return{
        "Count":len(result),
        "Serached":result
    }

# @app.post("/students/{studen}",response_model=Student)
# def add():
#     pass

# NLP sentiment analysis
@app.post("/analyze-feedback")
def analyze_feedback(v1:Feedback):
    result=analyze_sentiment(v1.text)
    return {
        "text":v1.text,
        "analysis":result
    }

# samrt search
@app.get("/search")
def smart_search(query:str):
    result=smart_search(students,query) #students is importeed from database.py and it is global
    if not result:
        raise HTTPException(
            status_code=404,
            detail="No student found with this name"
        )
    return{
        "Count":len(result),
        "students":result
    }