from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/about")
async def about():
    return {"name": "Anil", "role": "Flutter Developer"}


@app.get("/sum/{a}/{b}")
async def sum_numbers(a: int, b: int):
    return {
        "a": a,
        "b": b,
        "sum": a + b
    }
