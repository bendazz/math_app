from fastapi import FastAPI
import random  
from fastapi.staticfiles import StaticFiles 

app = FastAPI()

@app.get("/number")
async def get_number():
    return(random.randint(0,12))


app.mount("/", StaticFiles(directory="static", html=True), name="static")
