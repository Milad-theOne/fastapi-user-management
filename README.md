# FastAPI User Management API

## Description

This project is a simple RESTful API for managing users using FastAPI.

The API allows users to be created, retrieved, updated, and deleted. User data is stored locally using Python Pickle, and all data is automatically saved when the application shuts down.

This project was developed for learning FastAPI fundamentals and REST API development.

---

## Table of Contents

- [Features](#features)
- [Technologies](#technologies)
- [Installation](#installation)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Project Structure](#project-structure)
- [License](#license)

---

## Features

- Create a new user
- Retrieve all users
- Retrieve a user by ID
- Update user information
- Delete a user
- Automatic unique ID generation
- Persistent data storage using Pickle
- Automatic data saving when the application shuts down
- Proper HTTP status codes and error handling

---

## Technologies

- Python
- FastAPI
- Uvicorn
- Pydantic
- Pickle
- REST API

---

## Installation

### 1. Open the project folder

```bash
cd FastAPI-User-Management
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install fastapi uvicorn pydantic
```

### 5. Run the application

```bash
uvicorn main:app --reload
```

---

## Usage

After starting the server, open one of the following URLs:

### Home

```
http://127.0.0.1:8000
```

### Swagger UI

```
http://127.0.0.1:8000/docs
```

### ReDoc

```
http://127.0.0.1:8000/redoc
```

Use the Swagger interface to test all API endpoints.

---

## API Endpoints

| Method | Endpoint | Description |
|----------|----------------------|--------------------------------|
| GET | / | Home page |
| GET | /users | Retrieve all users |
| GET | /users/{user_id} | Retrieve a user by ID |
| POST | /users | Create a new user |
| PATCH | /users/{user_id} | Update an existing user |
| DELETE | /users/{user_id} | Delete a user |

### Example Request

**POST /users**

```json
{
    "name": "Milad",
    "age": 22
}
```

### Example Response

```json
{
    "message": "User created",
    "user": {
        "id": 1,
        "name": "Milad",
        "age": 22
    }
}
```

---

## Project Structure

```text
FastAPI-User-Management/

├── main.py
├── users.pickle
└── README.md
```

---

## License

This project was created for educational purposes.