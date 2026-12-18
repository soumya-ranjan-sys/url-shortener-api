
from pydantic import BaseModel, HttpUrl

class URLRequest(BaseModel):
    original_url: HttpUrl


class URLResponse(BaseModel):
    original_url: str
    short_code: str

class URLListresponse(URLResponse):
    id: int