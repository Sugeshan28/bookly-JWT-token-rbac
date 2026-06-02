from fastapi import APIRouter, status, Depends
from src.books.schemas import Book, BookUpdateModule,BookCreateModel
from typing import List
from fastapi.exceptions import HTTPException
from src.books.services import BookService
from src.db.main import get_session
from sqlmodel.ext.asyncio.session import AsyncSession
from src.auth.dependencies import AccessTokenBearer,RoleChecker

book_router = APIRouter()
book_service = BookService()
access_token_bearer = AccessTokenBearer()
role_checker = Depends(RoleChecker(['admin','user']))

@book_router.get("/", response_model=List[Book], dependencies=[role_checker])
async def get_all_books(
    session:AsyncSession = Depends(get_session),
    user_detail = Depends(access_token_bearer),
):

    print(user_detail )
    books = await book_service.get_all_books(session)
    return books


@book_router.post("/", status_code=status.HTTP_201_CREATED, dependencies=[role_checker])
async def create_a_books(
    book_data:BookCreateModel, 
    session:AsyncSession = Depends(get_session),
    user_detail = Depends(access_token_bearer)
):
    new_books = await book_service.create_book(book_data,session)
    if new_books:
        return new_books
    else:
        return None
    
@book_router.get("/{book_uid}",response_model=Book, dependencies=[role_checker])
async def get_books(
    book_uid:str, 
    session:AsyncSession = Depends(get_session),
    user_detail = Depends(access_token_bearer)
):
    book = await book_service.get_book(book_uid, session)

    if book:
        return book
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found.")


@book_router.patch("/{book_uid}",response_model = Book, dependencies=[role_checker])
async def update_books(
    book_uid:str, 
    update_book_data:BookUpdateModule,
    session:AsyncSession = Depends(get_session)
)->dict:
    
    update_book = await book_service.update_book(book_uid,update_book_data, session)

    if update_book:
        return update_book
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Input mismatch")

@book_router.delete("/{book_uid}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[role_checker])
async def delete_books(
    book_uid:str,
    session:AsyncSession = Depends(get_session),
    user_detail = Depends(access_token_bearer)
):
    
    book_delete = await book_service.delete_book(book_uid,session)

    if book_delete:
        return book_delete
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found.")