*** FastAPI ***

**Posts**
GET/posts/ ---> Get Post
POST/posts/ ---> Create Post
GET/posts/{id} ---> Get Post
PUT/posts/{id} ---> Update Post
DELETE/posts/{id} ---> Delete Post

**Users**
POST/users/ ---> Create User
GET/users/{id} ---> Get User

**Authentication**
POST/login ---> Login

**Vote**
POST/vote/ ---> Vote

**default**
GET/ ---> Root 

**Creation of virtual environment**
python3 -m venv <name> or py -3 -m venv <name>

**venv activation**
source venv/bin/activate

**1st Two Important things activation recheck before starting a project**
py -3 -m venv venv -> Its's create the virtual environment which isolated our required main or important python file
venv\Scripts\activate.bat -> This is used for actiavte the virtual environent and bot also .

**FastAPI (Installation)**
pip install fastapi[all]
pip freeze -> For see installation details 

**For start the server** **(THIS A MOST IMPORTANT COMMAND )** 
uvicorn main:app
uvicorn main:app --reload ---> This command is rapidly update the page at that time (it is very useful then previous one)


**THE REQUIRED THINGS**
POSTMAN 
