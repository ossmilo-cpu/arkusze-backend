from fastapi import FastAPI, HTTPException, Body
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from datetime import datetime

app = FastAPI()

# CORS - pozwala frontendowi na porcie 3000 komunikować się z backendem
origins = ["http://localhost:3000"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modele
class Sheet(BaseModel):
    material: str
    grade: str
    surface: str
    thickness: str
    length: float
    width: float
    quantity: int
    reserved: int = 0
    notes: str = ""
    role: str = "pełny dostęp"
    created_at: str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    updated_at: str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

sheets: List[Sheet] = []

# Dodawanie arkusza
@app.post("/sheets")
def add_sheet(sheet: Sheet):
    try:
        # konwersja długości i szerokości jeśli frontend wysyła string
        sheet.length = float(sheet.length)
        sheet.width = float(sheet.width)
        sheets.append(sheet)
        return sheet
    except ValueError:
        raise HTTPException(status_code=422, detail="Długość i szerokość muszą być liczbami")

# Pobieranie arkuszy
@app.get("/sheets")
def get_sheets():
    return sheets

# Usuwanie arkusza
@app.delete("/sheets/{index}")
def delete_sheet(index: int, payload: dict = Body(...)):
    role = payload.get("role")
    if role != "pełny dostęp":
        raise HTTPException(status_code=403, detail="Brak uprawnień do usunięcia")
    try:
        removed = sheets.pop(index)
        return {"detail": "Usunięto arkusz"}
    except IndexError:
        raise HTTPException(status_code=404, detail="Nie znaleziono arkusza")

# Rezerwacja arkusza
@app.post("/sheets/{index}/reserve")
def reserve_sheet(index: int, payload: dict = Body(...)):
    role = payload.get("role")
    count = payload.get("count")
    if role != "pełny dostęp":
        raise HTTPException(status_code=403, detail="Brak uprawnień do rezerwacji")
    if not isinstance(count, int):
        raise HTTPException(status_code=422, detail="Nieprawidłowa wartość rezerwacji")
    try:
        sheet = sheets[index]
        if count > sheet.quantity:
            raise HTTPException(status_code=422, detail="Rezerwacja nie może przekraczać ilości")
        sheet.reserved = count
        sheet.updated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return sheet
    except IndexError:
        raise HTTPException(status_code=404, detail="Nie znaleziono arkusza")
