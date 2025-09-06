from fastapi import APIRouter, HTTPException, Header, Response
from pydantic import BaseModel
from service import UserService

router = APIRouter()
service = UserService()

class UserCreateRequest(BaseModel):
    name: str

class UserUpdateRequest(BaseModel):
    name: str

@router.get("/")
def list_users():
    users = service.get_all()
    return users

@router.get("/{user_id}")
def get_user(user_id: int, if_none_match: str = Header(None), response: Response = None):
    user = service.get_one(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    etag = str(int(user.updated_at.timestamp()))
    response.headers["ETag"] = etag
    response.headers["Cache-Control"] = "public, max-age=60"

    if if_none_match == etag:
        response.status_code = 304
        return

    return user

@router.post("/", status_code=201)
def create_user(request: UserCreateRequest):
    user = service.create(request.name)
    return user

@router.put("/{user_id}")
def update_user(user_id: int, request: UserUpdateRequest):
    updated = service.update(user_id, request.name)
    if not updated:
        raise HTTPException(status_code=404, detail="User not found")
    return updated

@router.delete("/{user_id}", status_code=204)
def delete_user(user_id: int):
    deleted = service.delete(user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="User not found")
