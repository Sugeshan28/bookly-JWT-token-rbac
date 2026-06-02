from pydantic import BaseModel
import uuid
from datetime import datetime

class Book(BaseModel):
    uid:uuid.UUID
    title:str
    book_name:str
    author:str
    published_date:str
    page_count:int
    language:str
    created_date:datetime
    uploaded_date:datetime

class BookCreateModel(BaseModel):
    title:str
    book_name:str
    author:str
    publisher:str
    published_date:str
    page_count:int
    language:str

class BookUpdateModule(BaseModel):
    title:str
    book_name:str
    author:str
    page_count:int
    language:str