from fastapi import FastAPI

app = FastAPI(
    title="My Cloud Service",
    description="Мой первый облачный сервис"
)

@app.get("/")
def home():
    return {
        "status": "success",
        "message": "Cloud service is working!"
    }

@app.get("/sum")
def calculate_sum(a: float, b: float):
    return {
        "number1": a,
        "number2": b,
        "result": a + b
    }

@app.get("/multiply")
def calculate_multiply(a: float, b: float):
    return {
        "number1": a,
        "number2": b,
        "result": a * b
    }
