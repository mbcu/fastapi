"""გაკვეთილი 5ა: პირველი API FastAPI-ით.

გაშვება:  uv run fastapi dev src/api/main.py
დოკუმენტაცია (ავტომატური):  http://127.0.0.1:8000/docs
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from api.fit import fit_percent, missing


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

# ჩემი skills. set-ში `in` ელემენტს პირდაპირ პოულობს (O(1)), ციკლის გარეშე.
MY_SKILLS = {"python", "typescript", "docker"}
SKILL_LEVELS = {"python": 1, "typescript": 2, "docker": 2}


# Endpoint 1: ფიქსირებული მისამართი, პარამეტრების გარეშე.
# Nest: @Get('health'). ასეთი endpoint-ით ამოწმებენ, ცოცხალია თუ არა სერვისი.
# GET /health  →  {"status": "ok"}
@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


# Endpoint 2: path პარამეტრი.
# {name} მისამართის ნაწილია, FastAPI მას `name` არგუმენტად გადასცემს
# (სახელები უნდა ემთხვეოდეს). Nest: @Get('skills/:name') + @Param('name').
# GET /skills/Python  →  {"skill": "Python", "known": true}
@app.get("/skills/{name}")
def skills(name: str) -> dict:
    # lower() მომხმარებლის მონაცემზე: Python, PYTHON, python ერთნაირად ითვლება.
    result = name.lower() in MY_SKILLS
    # გასაღებების სახელები კონტრაქტია: frontend ზუსტად "known"-ს ელოდება.
    return {"skill": name, "known": result}


@app.get("/skills/{name}/level")
def get_skill_level(name: str) -> dict:
    key = name.lower()
    if key not in SKILL_LEVELS:
        raise HTTPException(status_code=404, detail=f"Skill not found: {name}")
    return {"skill": name, "level": SKILL_LEVELS[key]}


@app.post("/fit")
def fit(vacancy: Vacancy) -> FitResult:
    result = fit_percent(vacancy.required, vacancy.nice, MY_SKILLS)
    missed = missing(vacancy.required, vacancy.nice, MY_SKILLS)
    return FitResult(title=vacancy.title, fit=round(result), missing=missed)


# Endpoint 3: query პარამეტრები (?a=2&b=3).
# არგუმენტი, რომელიც მისამართში {}-ით არ წერია, query-დან მოდის. Nest: @Query().
# `: int` სამ რამეს აკეთებს: ტექსტს რიცხვად გარდაქმნის ("2" → 2),
# ამოწმებს (არასწორზე 422) და /docs-ში აღწერს. ტიპის გარეშე "2" + "3" = "23".
# GET /add?a=2&b=3    →  {"result": 5}
# GET /add?a=2&b=abc  →  422, "Input should be a valid integer"
# GET /add?a=2        →  422, "Field required" (b არასავალდებულო იქნება: `b: int = 0`)
@app.get("/add")
def add(a: int, b: int) -> dict:
    return {"result": a + b}
