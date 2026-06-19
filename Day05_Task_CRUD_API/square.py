from fastapi import FastAPI

app = FastAPI()


@app.get("/hello/{name}")
def hello(name: str):

    return {
        "message": f"Hello, {name}!"
    }


@app.get("/square/{n}")
def square(n: int):

    return {
        "input": n,
        "result": n * n
    }