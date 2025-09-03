from pydantic import BaseModel

class Query(BaseModel):
    image_b64: str
    question: str
