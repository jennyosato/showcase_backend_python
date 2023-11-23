from fastapi import FastAPI

import utils.transport
import utils.session
app = FastAPI()


@app.get("/")
def index():
    return {"data": "Hello Jenny!😎"}
