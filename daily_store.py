import json
import os
from typing import List, Dict, Any

# Support DATA_DIR for Docker/Deployment
DATA_DIR = os.getenv("DATA_DIR", ".")
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR, exist_ok=True)

DAILY_POSTS_FILE = os.path.join(DATA_DIR, "daily_posts.json")

def _load_data() -> Dict[str, Any]:
    """
    Loads data from the JSON file.
    """
    if not os.path.exists(DAILY_POSTS_FILE):
        return {"pending": []}
    try:
        with open(DAILY_POSTS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if "pending" not in data:
                data["pending"] = []
            return data
    except (json.JSONDecodeError, IOError):
        return {"pending": []}

def _save_data(data: Dict[str, Any]):
    """
    Saves data to the JSON file.
    """
    try:
        with open(DAILY_POSTS_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except IOError as e:
        print(f"Error saving daily posts: {e}")

def AddPost(item: Dict[str, Any]):
    """
    Adds a new post to the pending list.
    """
    data = _load_data()
    data["pending"].append(item)
    _save_data(data)

def GetPendingPosts() -> List[Dict[str, Any]]:
    """
    Retrieves the list of pending posts.
    """
    data = _load_data()
    return data["pending"]

def ClearPendingPosts():
    """
    Clears the pending posts.
    """
    data = _load_data()
    data["pending"] = []
    _save_data(data)
