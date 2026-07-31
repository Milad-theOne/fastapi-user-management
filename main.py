from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pickle
import signal
import sys

app = FastAPI()


try:
    with open("users.pickle", "rb") as file:
        data = pickle.load(file)

        users = data["users"]
        next_id = data["next_id"]

except (FileNotFoundError, EOFError):
    users = []
    next_id = 1



def save_users():
    data = {
        "users": users,
        "next_id": next_id
    }

    with open("users.pickle", "wb") as file:
        pickle.dump(
            data,
            file,
            protocol=pickle.HIGHEST_PROTOCOL
        )



def signal_handler(sig, frame):
    print("\nSaving users...")
    save_users()
    print("Users saved.")
    sys.exit(0)



signal.signal(signal.SIGINT, signal_handler)
signal.signal(signal.SIGTERM, signal_handler)



class User(BaseModel):
    name: str
    age: int



@app.get("/")
def home():
    return {
        "message": "Hello FastAPI"
    }



@app.post("/users", status_code=201)
def create_user(user: User):

    global next_id

    new_user = {
        "id": next_id,
        "name": user.name,
        "age": user.age
    }

    users.append(new_user)

    next_id += 1

    return {
        "message": "User created",
        "user": new_user
    }



@app.get("/users")
def get_users():

    return {
        "users": users
    }



@app.get("/users/{user_id}")
def get_user(user_id: int):

    for user in users:

        if user["id"] == user_id:
            return {
                "user": user
            }

    raise HTTPException(
        status_code=404,
        detail="User not found"
    )



@app.patch("/users/{user_id}")
def update_user(user_id: int, new_user: User):

    for user in users:

        if user["id"] == user_id:

            user["name"] = new_user.name
            user["age"] = new_user.age

            return {
                "message": "User updated",
                "user": user
            }

    raise HTTPException(
        status_code=404,
        detail="User not found"
    )



@app.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int):

    for user in users:

        if user["id"] == user_id:

            users.remove(user)

            return

    return