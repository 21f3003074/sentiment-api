from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# ADD THIS BLOCK
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class CommentRequest(BaseModel):
    comment: str

@app.post("/comment")
async def analyze_comment(request: CommentRequest):
    text = request.comment.lower()

    positive_words = ["good", "great", "amazing", "love", "excellent", "awesome"]
    negative_words = ["bad", "terrible", "worst", "hate", "poor", "awful"]

    if any(word in text for word in positive_words):
        return {"sentiment": "positive", "rating": 5}
    elif any(word in text for word in negative_words):
        return {"sentiment": "negative", "rating": 1}
    else:
        return {"sentiment": "neutral", "rating": 3}
