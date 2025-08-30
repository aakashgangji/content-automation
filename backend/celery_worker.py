from celery import Celery
import os
from dotenv import load_dotenv
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from datetime import datetime
import models

load_dotenv()

# Celery configuration
celery_app = Celery(
    "content_platform",
    broker=os.getenv("REDIS_URL"),
    backend=os.getenv("REDIS_URL")
)

celery_app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
)

# Database connection for Celery tasks
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@celery_app.task(name="publish_post")
def publish_post_task(post_id: int):
    """
    Celery task to publish a scheduled post
    """
    db = SessionLocal()
    try:
        # Get the post
        post = db.query(models.ContentPost).filter(models.ContentPost.id == post_id).first()
        if not post:
            print(f"Post {post_id} not found")
            return
        
        # Update post status and posted_at time
        post.status = "posted"
        post.posted_at = datetime.utcnow()
        
        # Log the action (in a real app, this would call social media APIs)
        print(f"Posting content: {post.content_text}")
        
        db.commit()
        print(f"Post {post_id} published successfully")
        
    except Exception as e:
        print(f"Error publishing post {post_id}: {e}")
        db.rollback()
    finally:
        db.close()

# Alias for easier import
publish_post_task = celery_app.task(publish_post_task)
