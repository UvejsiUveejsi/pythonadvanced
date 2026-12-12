from typing import List,Optional
import sqlite3
from app.models import Item
from app.database import get_db_conn

def create_item(item:Item)->int:
    conn=get_db_conn()
    cursor=conn.cursor()
    cursor.execute(f"INSERT INTO items (name,description) VALUES (?,?)",(item.name,item.description))
    conn.commit()
    conn.close()
    return cursor.lastrowid

