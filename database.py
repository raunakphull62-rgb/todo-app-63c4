from supabase import create_client, Client
from typing import Optional
from fastapi import HTTPException
import os

SUPABASE_URL = os.getenv('SUPABASE_URL')
SUPABASE_KEY = os.getenv('SUPABASE_KEY')
SUPABASE_SECRET = os.getenv('SUPABASE_SECRET')

if not SUPABASE_URL or not SUPABASE_KEY or not SUPABASE_SECRET:
    raise HTTPException(status_code=500, detail="Supabase environment variables not set")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

async def get_supabase() -> Client:
    return supabase

async def get_supabase_user(user_id: str) -> Optional[dict]:
    try:
        data = await supabase.from_('users').select('*').eq('id', user_id).execute()
        return data.data[0] if data.data else None
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

async def get_supabase_todo(todo_id: str) -> Optional[dict]:
    try:
        data = await supabase.from_('todos').select('*').eq('id', todo_id).execute()
        return data.data[0] if data.data else None
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

async def create_supabase_todo(data: dict) -> dict:
    try:
        result = await supabase.from_('todos').insert([data]).execute()
        return result.data[0]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

async def update_supabase_todo(todo_id: str, data: dict) -> dict:
    try:
        result = await supabase.from_('todos').update(data).eq('id', todo_id).execute()
        return result.data[0]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

async def delete_supabase_todo(todo_id: str) -> None:
    try:
        await supabase.from_('todos').delete().eq('id', todo_id).execute()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))