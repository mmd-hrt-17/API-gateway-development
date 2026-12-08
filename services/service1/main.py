from typing import Dict

from fastapi import FastAPI, HTTPException, Request, status

app = FastAPI(
    title="User Management Service",
    description="API Gateway Service 1 - User Management",
    version="1.0.0",
)

# In-memory user database
database: Dict[int, dict] = {
    1: {
        "id": 1,
        "name": "Ali Ahmadi",
        "email": "ali@example.com",
        "role": "admin",
        "active": True,
    },
    2: {
        "id": 2,
        "name": "Sara Mohammadi",
        "email": "sara@example.com",
        "role": "customer",
        "active": True,
    },
    3: {
        "id": 3,
        "name": "Reza Karimi",
        "email": "reza@example.com",
        "role": "customer",
        "active": False,
    },
}


def extract_trace_context(request: Request) -> dict:
    return {
        "traceparent": request.headers.get("traceparent"),
        "x_request_id": request.headers.get("x-request-id"),
        "consumer": request.headers.get("x-consumer-username", "anonymous"),
    }


@app.get("/", status_code=status.HTTP_200_OK)
async def home(request: Request):
    return {
        "service": "user-management-service",
        "message": "Service 1 is running",
        "trace": extract_trace_context(request),
    }


@app.get("/status", status_code=status.HTTP_200_OK)
async def health_check(request: Request):
    return {
        "service": "user-management-service",
        "status": "healthy",
        "trace": extract_trace_context(request),
    }


@app.get("/hello", status_code=status.HTTP_200_OK)
async def hello(request: Request):
    return {
        "service": "user-management-service",
        "message": "Hello from Service 1",
        "trace": extract_trace_context(request),
    }


@app.get("/api/users", status_code=status.HTTP_200_OK)
async def list_users(request: Request):
    return {
        "service": "user-management-service",
        "trace": extract_trace_context(request),
        "count": len(database),
        "data": list(database.values()),
    }


@app.get("/api/users/{user_id}", status_code=status.HTTP_200_OK)
async def get_user(user_id: int, request: Request):
    if user_id not in database:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    return {
        "service": "user-management-service",
        "trace": extract_trace_context(request),
        "data": database[user_id],
    }

