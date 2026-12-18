
import secrets
import string

from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.schemas import URLRequest, URLResponse, URLListresponse
from app.database import engine, Base, get_db
from app import models

app = FastAPI()
Base.metadata.create_all(bind=engine)

def generate_short_code():
    characters = string.ascii_letters + string.digits

    short_code = "".join(
        secrets.choice(characters) for _ in range(6)
    )

    return short_code 


@app.get("/")
def home():
    return {"message": "URL Shortner API is running!"}


@app.post("/shorten", response_model=URLResponse)
def shorten_url(
    url_data: URLRequest,
    db: Session = Depends(get_db)
):
    for _ in range(10):
        short_code = generate_short_code()

        existing_url = db.query(models.URL).filter(
            models.URL.short_code == short_code
        ).first()

        if existing_url is None:
            break
    else:
        raise HTTPException(
            status_code=503,
            detail="Unable to generate unique short code."
        )
    
    new_url = models.URL(
        original_url=str(url_data.original_url),
        short_code=short_code
    )

    try:
        db.add(new_url)
        db.commit()
        db.refresh(new_url)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Short code already exists."
        )


    return{
        "original_url": new_url.original_url,
        "short_code": new_url.short_code
    }

@app.get("/urls", response_model=list[URLListresponse])
def get_all_urls(db: Session = Depends(get_db)):
    urls = db.query(models.URL).all()

    return urls

@app.delete("/urls/{url_id}")
def delete_url(url_id: int, db: Session = Depends(get_db)):
    url = db.query(models.URL).filter(
        models.URL.id == url_id
    ).first()

    if url is None:
        raise HTTPException(
            status_code=404,
            detail="URL not found."
        )

    db.delete(url)
    db.commit()

    return{"message": "URL deleted successfully."}


@app.get("/{short_code}")
def redirect_url(short_code: str, db: Session = Depends(get_db)):

    url = db.query(models.URL).filter(
        models.URL.short_code == short_code
    ).first()

    if url is None:
        raise HTTPException(
            status_code=404,
            detail="Short URL not found"
        )

    return RedirectResponse(url.original_url)