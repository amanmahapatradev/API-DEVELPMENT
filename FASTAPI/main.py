from fastapi import FastAPI

app = FastAPI()

# reuest Get model url: "/"

@app.get("/")
def root():
    return {"message": "Welocome to the api !"}

@app.get("/posts")
def get_posts():
    return {"data": "This is your posts."}
