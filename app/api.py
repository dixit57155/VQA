
from fastapi import FastAPI
from pydantic import BaseModel
import base64
import io
from PIL import Image
from models.vlm_infer import VLM

app = FastAPI()
vlm = VLM()  # Load model once at startup

class Query(BaseModel):
    image_b64: str
    question: str

@app.post("/v1/answer")
def answer(q: Query):
    image_data = base64.b64decode(q.image_b64)
    image = Image.open(io.BytesIO(image_data)).convert("RGB")
    image.save("/tmp/input.jpg")
    ans = vlm.answer("/tmp/input.jpg", q.question)
    return {"answer": ans}

