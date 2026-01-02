from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from asgiref.sync import sync_to_async

from app.db.repositories.post_repository import PostRepository



router = APIRouter()


class PostCreate(BaseModel):
    title: str
    content: str


class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None


class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True


@router.get("/posts/", tags=["posts"], response_model=List[PostResponse])
async def get_posts():
    """Get all posts"""
    posts = await sync_to_async(PostRepository.get_all)()
    return [
        PostResponse(
            id=post.id,
            title=post.title,
            content=post.content,
            created_at=post.created_at.isoformat(),
            updated_at=post.updated_at.isoformat()
        ) for post in posts
    ]


@router.get("/posts/{post_id}", tags=["posts"], response_model=PostResponse)
async def get_post(post_id: int):
    """Get a post by ID"""
    post = await sync_to_async(PostRepository.get_by_id)(post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return PostResponse(
        id=post.id,
        title=post.title,
        content=post.content,
        created_at=post.created_at.isoformat(),
        updated_at=post.updated_at.isoformat()
    )


@router.post("/posts/", tags=["posts"], response_model=PostResponse, status_code=201)
async def create_post(post_data: PostCreate):
    """Create a new post"""
    post = await sync_to_async(PostRepository.create)(title=post_data.title, content=post_data.content)
    return PostResponse(
        id=post.id,
        title=post.title,
        content=post.content,
        created_at=post.created_at.isoformat(),
        updated_at=post.updated_at.isoformat()
    )


@router.put("/posts/{post_id}", tags=["posts"], response_model=PostResponse)
async def update_post(post_id: int, post_data: PostUpdate):
    """Update a post by ID"""
    post = await sync_to_async(PostRepository.update)(post_id, title=post_data.title, content=post_data.content)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return PostResponse(
        id=post.id,
        title=post.title,
        content=post.content,
        created_at=post.created_at.isoformat(),
        updated_at=post.updated_at.isoformat()
    )


@router.delete("/posts/{post_id}", tags=["posts"], status_code=204)
async def delete_post(post_id: int):
    """Delete a post by ID"""
    deleted = await sync_to_async(PostRepository.delete)(post_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Post not found")
    return None