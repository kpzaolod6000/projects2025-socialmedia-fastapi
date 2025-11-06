from fastapi import APIRouter, HTTPException

from src.models.post import (
    Comment,
    CommentIn,
    UserPost,
    UserPostIn,
    UserPostWithComments,
)

router = APIRouter()
post_table = {}
comment_table = {}


def find_post(int_id) -> UserPost | None:
    return post_table.get(int_id)


@router.post("/post", response_model=UserPost, status_code=201)
async def create_post(post: UserPostIn):
    data = post.model_dump()
    new_id = len(post_table) + 1
    new_post = UserPost(id=new_id, **data)
    post_table[new_id] = new_post
    return new_post


@router.get("/post", response_model=list[UserPost], status_code=200)
async def get_posts():
    return list(post_table.values())


@router.post("/comment", response_model=Comment, status_code=201)
async def create_comment(comment: CommentIn):
    post = find_post(comment.post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    data = comment.model_dump()
    new_id = len(comment_table) + 1
    new_comment = Comment(id=new_id, **data)
    comment_table[new_id] = new_comment
    return new_comment


@router.get("/post/{post_id}/comments", response_model=list[Comment], status_code=200)
async def get_comments_for_post(post_id: int):
    post = find_post(post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    comments = [
        comment for comment in comment_table.values() if comment.post_id == post_id
    ]
    return comments


@router.get(
    "/post/{post_id}/with-comments",
    response_model=UserPostWithComments,
    status_code=200,
)
async def get_post_with_comments(post_id: int):
    post = find_post(post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    # comments = [
    #     comment for comment in comment_table.values() if comment.post_id == post_id
    # ]
    # return UserPostWithComments(post=post, comments=comments)
    # other way to return the same result

    return UserPostWithComments(
        post=post, comments=await get_comments_for_post(post_id)
    )
