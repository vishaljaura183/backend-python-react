from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
# from ai_utils import generate_blog_title
from database.database import Mysqldb
import mysql.connector
from transformers import pipeline

# from .models.models import CreateSchema
from models.models import CreateSchema

from google.oauth2 import id_token
from google.auth.transport import requests as grequests

app = FastAPI()
mycon = Mysqldb()
# print(mycon.getConnection())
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

class TokenRequest(BaseModel):
    token: str

@app.post("/generate-title")
def generate_title(blog: BlogContent):
    title = 'Testing3'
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

@app.post("/verify-token")
def verify_google_token(request: TokenRequest):
    print(request.token)
    if not request.token:
        raise HTTPException(status_code=400, detail="Token is required")
    try:
        idinfo = id_token.verify_oauth2_token(
            request.token,
            grequests.Request(),
            "204094864237-i6f53hhl6g8480hgv8nrlrseigph1f3j.apps.googleusercontent.com"
        )
        return {
            "user_id": idinfo["sub"],
            "email": idinfo["email"],
            "name": idinfo.get("name", ""),
            "picture": idinfo.get("picture", ""),
        }
    except ValueError:
        raise HTTPException(status_code=401, detail="Invalid token")