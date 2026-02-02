import sqlite3
import os

# Support DATA_DIR for Docker/Deployment
DATA_DIR = os.getenv("DATA_DIR", ".")
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR, exist_ok=True)

DB_FILE = os.path.join(DATA_DIR, "posted.db")

# Initialize database connection
# Note: In a production environment with heavy concurrency, consider using a connection pool or aiosqlite.
conn = sqlite3.connect(DB_FILE, check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS posts (
    id TEXT PRIMARY KEY
)
""")
conn.commit()

def IsPosted(postId: str) -> bool:
    """
    Checks if a post has already been processed.
    
    Args:
        postId (str): The unique identifier of the post.
        
    Returns:
        bool: True if the post exists in the database, False otherwise.
    """
    try:
        cursor.execute("SELECT 1 FROM posts WHERE id=?", (postId,))
        return cursor.fetchone() is not None
    except sqlite3.Error as e:
        print(f"Database error in IsPosted: {e}")
        return False

def MarkPosted(postId: str):
    """
    Marks a post as processed in the database.
    
    Args:
        postId (str): The unique identifier of the post.
    """
    try:
        cursor.execute("INSERT OR IGNORE INTO posts VALUES (?)", (postId,))
        conn.commit()
    except sqlite3.Error as e:
        print(f"Database error in MarkPosted: {e}")
