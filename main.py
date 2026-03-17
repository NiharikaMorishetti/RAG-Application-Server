from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

import supabase
from routes import users,projects

load_dotenv()

#create FastAPI app
app = FastAPI(
    title="My First RAG Project",
    description="Backend API for my RAG Engineering Application",
    version="1.0.0"
)

#Configure cors to allow localhost/other methods
app.add_middleware(
    CORSMiddleware,
    allow_origins = ["http://localhost:3000"],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)

app.include_router(users.router)
app.include_router(projects.router)

@app.get("/")
async def root():
    return {"message" : "My RAG application is up and running"}

@app.get("/health")
async def health_check():
    return {"status" : "healthy",
            "version" :"1.0.0"}

@app.post("/posts")
async def get_all_posts():
    """Get all blog posts"""
    try:
        result = supabase.table("posts").select("*").order("created_at", desc=True).execute()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail = str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload = True)
