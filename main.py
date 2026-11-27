# ==========================================
# main.py  ->  The project starts from here
# Run:  uvicorn main:app --reload
# ==========================================
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from db import engine, base
from model import fruit, stock   # importing models registers the tables
from routers import fruit_controller

# Create the tables in the database if they don't exist yet
base.metadata.create_all(bind=engine)

app = FastAPI(title="Fruit Inventory Management")



# API routes: /fruits ...
app.include_router(fruit_controller.router)

