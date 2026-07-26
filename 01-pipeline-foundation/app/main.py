"""
File Name:      main.py
Description:    This is the main server file
Project:        CI-CD-PIPELINE
Author:         BUDDHABHUSHAN WAGHMARE
Email:          buddhabhushan.waghmare.2322@gmail.com
Created Date:   2026-07-26
Last Modified:  2026-07-26 16:48:38
Version:        1.0.0
-----------------------------------------------------------------
Copyright (c) 2026 Buddhabhushan Waghmare. All rights reserved.
"""

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
