from fastapi import APIRouter, HTTPException, status
from schemas import UserCreate, UserResponse, UserUpdate
from database import USERS_DB

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/", response_model=list[UserResponse])
def get_users():
    """Get all users"""
    return USERS_DB


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    """Get a user by ID"""
    user = next((u for u in USERS_DB if u["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate):
    """Create a new user"""
    # Check if email already exists
    if any(u["email"] == user.email for u in USERS_DB):
        raise HTTPException(status_code=400, detail="Email already exists")
    
    new_user = {
        "id": max([u["id"] for u in USERS_DB]) + 1 if USERS_DB else 1,
        **user.model_dump()
    }
    USERS_DB.append(new_user)
    return new_user


@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserUpdate):
    """Update a user"""
    db_user = next((u for u in USERS_DB if u["id"] == user_id), None)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    update_data = user.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        db_user[field] = value
    
    return db_user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int):
    """Delete a user"""
    global USERS_DB
    user = next((u for u in USERS_DB if u["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    USERS_DB = [u for u in USERS_DB if u["id"] != user_id]
    return None
