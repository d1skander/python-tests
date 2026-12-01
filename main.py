from fastapi import FastAPI, File, UploadFile

from typing import Annotated


import uvicorn


app = FastAPI()


@app.post("/create/")
def create_file(file: Annotated[bytes, File()]):
    return {"size": len(file)}


@app.post("/upload/")
def create_file(file: UploadFile):
    return {"filename": file.file}


if __name__ == "__main__":
    uvicorn.run("main:app", port=7979, log_level="info", reload=True)