import base64
from typing import Optional

from fastapi import FastAPI, Header
from pydantic import BaseModel


app = FastAPI()


@app.get("/")
async def read_root():
    return {"message": "Hello World"}


@app.get("/greet1/{name}")
async def read_name(name: str) -> dict:
    return {"message": f"Hello {name}"}


@app.get("/greet2")
async def greet_name(name: Optional[str] = "defaultname", age: int = 0) -> dict:
    return {
        "message": f"Hello {name}",
        "age": age,
    }


# {{base_url}}/greet2?name=&age=
# optional means name can de null or it takes default value
# but age cannot be null it will generate errors if age is not send in para meter it will take default value


class BookCreateModel(BaseModel):
    title: str
    author: str


@app.post("/create_book")
async def create_book(book_data: BookCreateModel):
    return {"title": book_data.title, "author": book_data.author}



app = FastAPI()


@app.get("/get_headers")
async def get_headers(
    Heaf: str = Header(None),
    Authorization: str = Header(None),
    user_agent: str = Header(None),
):
    request_headers = {}
    verify = False

    if Authorization:
        try:
            scheme, encoded = Authorization.split(" ")

            if scheme.lower() == "basic":
                decoded_bytes = base64.b64decode(encoded)
                decoded_str = decoded_bytes.decode("utf-8")
                username, password = decoded_str.split(":", 1)
                # (Pdb) decoded_str.split(":")
                # ['suman', 'suman', 'suman']
                # (Pdb) decoded_str.split(":", 1)
                # ['suman', 'suman:suman']
                if username == "suman" and password == "suman":
                    verify = True
        except Exception:
            verify = False
    request_headers["verify"] = verify
    request_headers["Heaf"] = Heaf
    request_headers["user_agent"] = user_agent

    return request_headers


books = [
    {
        "id": 1,
        "title": "Think Python",
        "author": "Allen B. Downey",
        "publisher": "O'Reilly Media",
        "published_date": "2021-01-01",
        "page_count": 1234,
        "language": "English",
    },
    {
        "id": 2,
        "title": "Django By Example",
        "author": "Antonio Mele",
        "publisher": "Packt Publishing Ltd",
        "published_date": "2022-01-19",
        "page_count": 2032,
        "language": "English",
    },
    {
        "id": 3,
        "title": "Fluent Python",
        "author": "Luciano Ramalho",
        "publisher": "O'Reilly Media",
        "published_date": "2022-03-15",
        "page_count": 792,
        "language": "English",
    },
    {
        "id": 4,
        "title": "Python Crash Course",
        "author": "Eric Matthes",
        "publisher": "No Starch Press",
        "published_date": "2019-05-03",
        "page_count": 544,
        "language": "English",
    },
    {
        "id": 5,
        "title": "Effective Python",
        "author": "Brett Slatkin",
        "publisher": "Addison-Wesley",
        "published_date": "2020-11-10",
        "page_count": 480,
        "language": "English",
    },
    {
        "id": 6,
        "title": "Learning FastAPI",
        "author": "Bill Lubanovic",
        "publisher": "O'Reilly Media",
        "published_date": "2023-07-21",
        "page_count": 350,
        "language": "English",
    },
]
