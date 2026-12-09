"""გაკვეთილი 5ა: პირველი API FastAPI-ით.

გაშვება:  uv run fastapi dev src/api/main.py
დოკუმენტაცია (ავტომატური):  http://127.0.0.1:8000/docs
"""

from typing import Annotated

from fastapi import Depends, FastAPI
from pydantic import BaseModel

from api.fit import fit_percent, missing
from api.skills import get_my_skills
from api.skills import router as skills_router
from api.config import Settings, get_settings


class Vacancy(BaseModel):
    title: str
    required: list[str]
    nice: list[str] = []


class FitResult(BaseModel):
    title: str
    fit: int
    missing: list[str] = []


# API-ის ობიექტი. NestJS-ში ეს NestFactory.create(AppModule)-ს შეესაბამება.
app = FastAPI()


app.include_router(skills_router)


@app.get("/info")
def get_info(settings: Annotated[Settings, Depends(get_settings)]) -> dict:
    return {"app": settings.app_name, "env": settings.app_env}


# Endpoint 1: ფიქსირებული მისამართი, პარამეტრების გარეშე.
# Nest: @Get('health'). ასეთი endpoint-ით ამოწმებენ, ცოცხალია თუ არა სერვისი.
# GET /health  →  {"status": "ok"}
@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/fit")
def fit(
    vacancy: Vacancy,
    my_skills: Annotated[set[str], Depends(get_my_skills)],
) -> FitResult:
    result = fit_percent(vacancy.required, vacancy.nice, my_skills)
    missed = missing(vacancy.required, vacancy.nice, my_skills)
    return FitResult(title=vacancy.title, fit=round(result), missing=missed)


@app.get("/add")
def add(a: int, b: int) -> dict:
    return {"result": a + b}
