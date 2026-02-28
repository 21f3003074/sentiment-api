from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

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

    positive_words = [
        "good", "great", "amazing", "love", "excellent", "awesome",
        "well", "well-structured", "easy", "helpful", "fantastic",
        "perfect", "nice", "satisfied"
    ]

    negative_words = [
        "bad", "terrible", "worst", "hate", "poor", "awful",
        "never", "fell apart", "disappointed", "delay", "late",
        "problem", "broken", "horrible"
    ]

    score = 0

    for word in positive_words:
        if word in text:
            score += 1

    for word in negative_words:
        if word in text:
            score -= 1

    # Decide sentiment + rating
    if score > 1:
        return {"sentiment": "positive", "rating": 5}
    elif score == 1:
        return {"sentiment": "positive", "rating": 4}
    elif score == 0:
        return {"sentiment": "neutral", "rating": 3}
    elif score == -1:
        return {"sentiment": "negative", "rating": 2}
    else:
        return {"sentiment": "negative", "rating": 1}
