import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List


app = FastAPI()

class UserInput(BaseModel):
    age: int
    salary: int

@app.post("/predict")
def predict(data: UserInput):

    prediction = data.age * 1000 + data.salary

    return {
        "prediction": prediction
    }

@app.get("/cube/{number}")
def cube(number:int):
    return {
        "number": number,
        "cube": number * number * number
    }

@app.get("/bmi/{weight}/{height}")
def bmi(weight: float, height: float):
    bmi_value = weight / (height * height)
    return {
        "weight": weight,
        "height": height,
        "bmi": bmi_value
    }

class StudentMarks(BaseModel):
    marks: List[float]

@app.post("/average")
def calculate_average(data: StudentMarks):

    total = sum(data.marks)
    count = len(data.marks)

    average = total / count

    return {
        "marks": data.marks,
        "average": average
    }


@app.get("/square/{number}")
def square(number: int):
    return {
        "number": number,
        "square": number * number
    }

@app.get("/hello")
def hello():
    return {"name": "Mustakim"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)