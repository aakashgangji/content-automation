from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from database import get_db
import models
from auth import get_current_user
from ai_service import generate_post_content
from celery_worker import publish_post_task

router = APIRouter(prefix="/posts", tags=["posts"])

class PostCreate(BaseModel):
    content_text: str
    scheduled_at: Optional[datetime] = None

class PostUpdate(BaseModel):
    content_text: Optional[str] = None
    scheduled_at: Optional[datetime] = None

class PostResponse(BaseModel):
    id: int
    content_text: str
    status: str
    scheduled_at: Optional[datetime]
    posted_at: Optional[datetime]
    created_at: datetime
    
    class Config:
        from_attributes = True

class ContentGenerationRequest(BaseModel):
    topic: str

@router.post("/", response_model=PostResponse)
def create_post(post: PostCreate, current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    db_post = models.ContentPost(
        user_id=current_user.id,
        content_text=post.content_text,
        status="draft",
        scheduled_at=post.scheduled_at
    )
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    
    # If scheduled_at is set, schedule the post
    if post.scheduled_at:
        db_post.status = "scheduled"
        publish_post_task.apply_async(args=[db_post.id], eta=post.scheduled_at)
        db.commit()
    
    return db_post

@router.get("/", response_model=List[PostResponse])
def get_posts(current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    posts = db.query(models.ContentPost).filter(models.ContentPost.user_id == current_user.id).all()
    return posts

@router.put("/{post_id}", response_model=PostResponse)
def update_post(post_id: int, post_update: PostUpdate, current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    db_post = db.query(models.ContentPost).filter(
        models.ContentPost.id == post_id,
        models.ContentPost.user_id == current_user.id
    ).first()
    
    if not db_post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    if post_update.content_text is not None:
        db_post.content_text = post_update.content_text
    
    if post_update.scheduled_at is not None:
        db_post.scheduled_at = post_update.scheduled_at
        db_post.status = "scheduled"
        # Schedule the task
        publish_post_task.apply_async(args=[db_post.id], eta=post_update.scheduled_at)
    
    db.commit()
    db.refresh(db_post)
    return db_post

@router.delete("/{post_id}")
def delete_post(post_id: int, current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    db_post = db.query(models.ContentPost).filter(
        models.ContentPost.id == post_id,
        models.ContentPost.user_id == current_user.id
    ).first()
    
    if not db_post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    db.delete(db_post)
    db.commit()
    return {"message": "Post deleted successfully"}

@router.post("/generate")
def generate_content(request: ContentGenerationRequest):
    """Generate content using AI"""
    generated_content = generate_post_content(request.topic)
    return {"content": generated_content}
