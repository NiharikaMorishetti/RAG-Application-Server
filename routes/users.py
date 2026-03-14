from pydantic import BaseModel
from fastapi import HTTPException, APIRouter
from database import supabase

router = APIRouter(
    tags=["users"]
)

@router.post("/create-user")
async def clerk_webhook(webhook_data: dict):
    try:
        event_type = webhook_data.get("type")
        
        if event_type == "user.created":
            user_data = webhook_data.get("data",{})
            clerk_id = user_data.get("id")
        if not clerk_id:
            raise HTTPException(status_code=400,detail="No user found")
        
        result = supabase.table('users').insert(
            {"clerk_id": clerk_id}
        ).execute()

        return {
            "message" : "User saved succesfully",
            "data" : result.data[0]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Webhook creation failed: {str(e)}")