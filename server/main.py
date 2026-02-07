from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hehe, I can scrape youtube videos content"}
