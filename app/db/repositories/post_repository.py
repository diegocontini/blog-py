from typing import List, Optional
from django.core.exceptions import ObjectDoesNotExist

from app.db.models.post import Post



class PostRepository:
    """Repository for managing Post CRUD operations"""
    
    @staticmethod
    def create(title: str, content: str) -> Post:
        """Create a new post"""
        post = Post.objects.create(title=title, content=content)
        return post
    
    @staticmethod
    def get_by_id(post_id: int) -> Optional[Post]:
        """Get a post by ID"""
        try:
            return Post.objects.get(id=post_id)
        except ObjectDoesNotExist:
            return None
    
    @staticmethod
    def get_all() -> List[Post]:
        """Get all posts"""
        return list(Post.objects.all())
    
    @staticmethod
    def update(post_id: int, title: Optional[str] = None, content: Optional[str] = None) -> Optional[Post]:
        """Update a post by ID"""
        try:
            post = Post.objects.get(id=post_id)
            if title is not None:
                post.title = title
            if content is not None:
                post.content = content
            post.save()
            return post
        except ObjectDoesNotExist:
            return None
    
    @staticmethod
    def delete(post_id: int) -> bool:
        """Delete a post by ID"""
        try:
            post = Post.objects.get(id=post_id)
            post.delete()
            return True
        except ObjectDoesNotExist:
            return False
