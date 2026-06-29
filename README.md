# Task Manager API

A RESTful API for managing tasks and users built with FastAPI, SQLAlchemy, and async PostgreSQL.

## Architecture

```mermaid
graph LR
    A[Route Layer] -->|Receives Request| B[Service Layer]
    B -->|Business Logic| C[Repository Layer]
    C -->|Query/Update| D[Database]
    D -->|Returns Data| C
    C -->|Serialized Data| B
    B -->|Response Model| A
    A -->|JSON Response| E[Client]
```

## API Endpoints

### Task Endpoints

#### Create Task
- **Method**: `POST`
- **Path**: `/tasks`
- **Auth**: None
- **Status Code**: `201 Created`

**Request Body**:
```json
{
  "title": "Implement authentication",
  "description": "Add JWT token-based authentication",
  "status": "Pending",
  "assigned_to": 1
}
```

**Response**:
```json
{
  "id": 1,
  "title": "Implement authentication",
  "description": "Add JWT token-based authentication",
  "status": "Pending",
  "assigned_to": 1,
  "created_at": "2026-06-29T10:30:00Z"
}
```

**Error Responses**:
- `400 Bad Request`: Invalid status value or integrity error
  ```json
  {
    "detail": "Invalid status value"
  }
  ```
- `404 Not Found`: Employee ID not found
  ```json
  {
    "detail": "Employee ID not found"
  }
  ```

---

#### List All Tasks
- **Method**: `GET`
- **Path**: `/tasks`
- **Auth**: None
- **Status Code**: `200 OK`

**Response**:
```json
[
  {
    "id": 1,
    "title": "Implement authentication",
    "description": "Add JWT token-based authentication",
    "status": "Pending",
    "assigned_to": 1,
    "created_at": "2026-06-29T10:30:00Z"
  },
  {
    "id": 2,
    "title": "Write tests",
    "description": "Unit and integration tests",
    "status": "In progress",
    "assigned_to": 2,
    "created_at": "2026-06-29T11:00:00Z"
  }
]
```

**Error Responses**:
- `500 Internal Server Error`: Task listing failed
  ```json
  {
    "detail": "Task listing failed"
  }
  ```

---

#### Get Task by ID
- **Method**: `GET`
- **Path**: `/tasks/{id}`
- **Auth**: None
- **Status Code**: `200 OK`

**Path Parameters**:
- `id` (integer, required): Task ID

**Response**:
```json
{
  "id": 1,
  "title": "Implement authentication",
  "description": "Add JWT token-based authentication",
  "status": "Pending",
  "assigned_to": 1,
  "created_at": "2026-06-29T10:30:00Z"
}
```

**Error Responses**:
- `404 Not Found`: Task ID not found
  ```json
  {
    "detail": "Task ID not found"
  }
  ```

---

#### Update Task
- **Method**: `PUT`
- **Path**: `/tasks/{id}`
- **Auth**: None
- **Status Code**: `200 OK`

**Path Parameters**:
- `id` (integer, required): Task ID

**Request Body** (all fields optional):
```json
{
  "title": "Implement authentication v2",
  "description": "Add JWT token-based authentication with refresh tokens",
  "status": "In progress",
  "assigned_to": 2
}
```

**Response**:
```json
{
  "id": 1,
  "title": "Implement authentication v2",
  "description": "Add JWT token-based authentication with refresh tokens",
  "status": "In progress",
  "assigned_to": 2,
  "created_at": "2026-06-29T10:30:00Z"
}
```

**Error Responses**:
- `404 Not Found`: Task ID not found
  ```json
  {
    "detail": "Task ID not found"
  }
  ```
- `400 Bad Request`: Invalid status value or integrity error
  ```json
  {
    "detail": "Invalid status value"
  }
  ```

---

#### Delete Task
- **Method**: `DELETE`
- **Path**: `/tasks/{id}`
- **Auth**: None
- **Status Code**: `200 OK`

**Path Parameters**:
- `id` (integer, required): Task ID

**Response**:
```json
"Task Deleted"
```

**Error Responses**:
- `404 Not Found`: Task ID not found
  ```json
  {
    "detail": "Task ID not found"
  }
  ```
- `400 Bad Request`: Cannot delete completed task
  ```json
  {
    "detail": "Cannot delete a task that has been completed"
  }
  ```

---

### User Endpoints

#### Create User
- **Method**: `POST`
- **Path**: `/tasks/createusers`
- **Auth**: None
- **Status Code**: `200 OK`

**Request Body**:
```json
{
  "user_email": "john.doe@example.com",
  "user_name": "John Doe",
  "role": "Member"
}
```

**Response**:
```json
{
  "user_id": 1,
  "user_email": "john.doe@example.com",
  "user_name": "John Doe",
  "role": "Member"
}
```

**Error Responses**:
- `400 Bad Request`: User creation failed (duplicate email or integrity error)
  ```json
  {
    "detail": "User creation failed due to integrity error"
  }
  ```

---

#### List All Users
- **Method**: `GET`
- **Path**: `/tasks/listusers`
- **Auth**: None
- **Status Code**: `200 OK`

**Response**:
```json
[
  {
    "user_id": 1,
    "user_email": "john.doe@example.com",
    "user_name": "John Doe",
    "role": "Member"
  },
  {
    "user_id": 2,
    "user_email": "jane.smith@example.com",
    "user_name": "Jane Smith",
    "role": "Admin"
  }
]
```

**Error Responses**:
- `500 Internal Server Error`: User listing failed
  ```json
  {
    "detail": "User listing failed"
  }
  ```

---

## Error Codes

| Code | Description | Common Causes |
|------|-------------|---------------|
| `400 Bad Request` | The request is malformed or contains invalid data | Invalid status value, integrity constraint violation, deleted completed task, invalid assigned_to user |
| `404 Not Found` | The requested resource does not exist | Task ID not found, Employee ID not found |
| `422 Unprocessable Entity` | Request validation failed | Missing required fields, invalid data types, malformed JSON |
| `500 Internal Server Error` | Server-side error occurred | Database connection issues, unexpected exceptions |

---

## Data Models

### Task Status
Valid values: `Pending`, `In progress`, `Completed`

### User Role
Valid values: `Admin`, `Member`

---

## Running the API

```bash
# Install dependencies
pip install -r requirements.txt

# Run with uvicorn
uvicorn main:app --reload

# The API will be available at http://localhost:8000
# Docs: http://localhost:8000/docs
```
