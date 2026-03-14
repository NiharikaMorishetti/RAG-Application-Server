import os
from dotenv import load_dotenv
from supabase import create_client, Client

load_dotenv()

#Supabase Setup
supabase_url = os.getenv("SUPABSE_API_URL")
supabase_key = os.getenv("SUPABSE_SERVICE_KEY")

if not supabase_url or not supabase_key:
    raise ValueError("missing environmental details")

supabase = create_client(supabase_url, supabase_key)
