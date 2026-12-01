
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr

# Create FastAPI application
app = FastAPI(
    title="User Management REST API",
    description="A beginner-friendly REST API project",
    version="1.0.0"
)

# Temporary in-memory database
users = {}
next_user_id = 1


# Request data validation
class User(BaseModel):
    name: str
    email: EmailStr


# HOME ENDPOINT
@app.get("/")
def home():
    return {
        "message": "Welcome to User Management REST API"
    }


# 1. CREATE USER - POST
@app.post(
    "/users",
    status_code=status.HTTP_201_CREATED
)
def create_user(user: User):

    global next_user_id

    new_user = {
        "id": next_user_id,
        "name": user.name,
        "email": user.email
    }

    users[next_user_id] = new_user

    next_user_id += 1

    return new_user


# 2. GET ALL USERS - GET
@app.get("/users")
def get_users():

    return list(users.values())


# 3. GET USER BY ID - GET
@app.get("/users/{user_id}")
def get_user(user_id: int):

    if user_id not in users:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return users[user_id]


# 4. UPDATE USER - PUT
@app.put("/users/{user_id}")
def update_user(user_id: int, user: User):

    if user_id not in users:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    updated_user = {
        "id": user_id,
        "name": user.name,
        "email": user.email
    }

    users[user_id] = updated_user

    return updated_user


# 5. DELETE USER - DELETE
@app.delete(
    "/users/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_user(user_id: int):

    if user_id not in users:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    del users[user_id]

    return None
