from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from ai_utils import generate_blog_title



import mysql.connector
from transformers import pipeline

from server.database.database import Mysqldb
from server.models.models import CreateSchema

app = FastAPI()

mycon = Mysqldb()

objSchema = CreateSchema()
objSchema.CreateTables()

# Allow frontend to access the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class BlogRequest(BaseModel):
    # title: str
    title: str
    content: str

class ContentOnly(BaseModel):
    content: str

class BlogContent(BaseModel):
    content: str

@app.post("/generate-title")
def generate_title(blog: BlogContent):
    title = generate_blog_title(blog.content)
    return {"title": title}

# Inside main.py (after defining app)
@app.on_event("startup")
async def startup():
    pass
    # async with engine.begin() as conn:
    #     await conn.run_sync(Blog.metadata.create_all)

@app.post("/save-blog")
def save_blog(blog: BlogRequest):
    try:

        connec = mycon.getConnection()
        cursor = connec.cursor()
        query = "INSERT INTO blogs (title, content) VALUES (%s, %s)"
        cursor.execute(query, (blog.title, blog.content))
        connec.commit()
        cursor.close()
        return {"message": "Blog saved successfully!"}
    finally:
        # connec.close()
        return {"message": "Blog saved successfully in Finally!"}
    # async with SessionLocal() as session:
    #     blog = Blog(title=data.content[:60], content=data.content)  # Temp title, replace with real one
    #     session.add(blog)
    #     await session.commit()
    #     await session.refresh(blog)
    #     return {"message": "Blog saved", "id": blog.id}

@app.get("/blogs")
async def get_blogs():
    pass
    # async with SessionLocal() as session:
    #     result = await session.execute(select(Blog))
    #     blogs = result.scalars().all()
    #     return [{"id": b.id, "title": b.title, "content": b.content} for b in blogs]

