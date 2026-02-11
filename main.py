from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

cars = []

class Car(BaseModel):
    id: int
    owner: str
    brand: str
    problem: str
    status: str

@app.get("/")
def home():
    return {"message": "Car Service Tracking API Running"}

# CREATE
@app.post("/cars")
def add_car(car: Car):
    for c in cars:
        if c.id == car.id:
            raise HTTPException(status_code=400, detail={"error": "Car ID already exists"})
    cars.append(car)
    return {"status": "Car added"}

# READ ALL
@app.get("/cars", response_model=List[Car])
def get_cars():
    return cars

# READ ONE 
@app.get("/cars/{car_id}")
def get_car(car_id: int):
    for car in cars:
        if car.id == car_id:
            return car
    raise HTTPException(status_code=404, detail={"error": "Car not found"})

# UPDATE
@app.put("/cars/{car_id}")
def update_car(car_id: int, updated_car: Car):
    for i, car in enumerate(cars):
        if car.id == car_id:
            cars[i] = updated_car
            return {"status": "Updated"}
    raise HTTPException(status_code=404, detail={"error": "Car not found"})

# DELETE
@app.delete("/cars/{car_id}")
def delete_car(car_id: int):
    for car in cars:
        if car.id == car_id:
            cars.remove(car)
            return {"status": "Deleted"}
    raise HTTPException(status_code=404, detail={"error": "Car not found"})
