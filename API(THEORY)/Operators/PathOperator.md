@app.get("/")
def root():
   retutn {"message": "Hello World"}

@ ---> Decorator 
.get --> Model
("/") --> Path
root() --> Function

**Post Operations**
Create ---> POST ---> /posts ---> @app("./posts")
Read ---> GET ---> /posts/:id ---> @app.get("./posts/{id})
Read ---> GET ---> /posts ---> @app.get("./posts)
Update ---> PUT/PAICH ---> /posts/:id ---> @app.put("./posts/{id})
Delete ---> DELETE ---> ./posts/:id ---> @app.delete("./posts/{id})