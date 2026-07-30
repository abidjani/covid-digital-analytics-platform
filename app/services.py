from pathlib import Path
from functools import lru_cache
from datetime import datetime

import pandas as pd

from app.database.mongodb import comments_collection
from app.models.comment import CommentCreate

BASE_DIR = Path(__file__).resolve().parent.parent
PARQUET_PATH = BASE_DIR / "data" / "processed" / "analytics_parquet"


@lru_cache(maxsize=1)
def load_data():
    df = pd.read_parquet(PARQUET_PATH)

    # Make all missing values JSON-compatible
    df = df.astype(object)
    df = df.where(pd.notnull(df), None)

    return df


def create_comment(comment: CommentCreate):
    comment_data = comment.model_dump()

    comment_data["created_at"] = datetime.utcnow()

    result = comments_collection.insert_one(comment_data)

    return {
        "id": str(result.inserted_id),
        "message": "Comment created successfully"
    }


def get_comments():
    comments = []

    for comment in comments_collection.find():
        comment["_id"] = str(comment["_id"])
        comments.append(comment)

    return comments