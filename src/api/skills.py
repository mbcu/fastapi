from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException

router = APIRouter(prefix="/skills", tags=["skills"])


# Dependency-ები: ჩვეულებრივი ფუნქციები. FastAPI მათ თავად იძახებს
# და შედეგს endpoint-ს არგუმენტად აწვდის (Nest: @Injectable service).
def get_my_skills() -> set[str]:
    return {"python", "typescript", "docker"}


def get_my_skill_level() -> dict[str, int]:
    return {"python": 1, "typescript": 2, "docker": 2}


# Depends იწერება ფუნქციის სათაურში (def-ის ფრჩხილებში), როგორც name: str.
# შიგნით my_skills უკვე ჩვეულებრივი set-ია.
@router.get("/{name}")
def skills(
    name: str,
    my_skills: Annotated[set[str], Depends(get_my_skills)],
) -> dict:
    # lower() მომხმარებლის მონაცემზე: Python, PYTHON, python ერთნაირად ითვლება.
    result = name.lower() in my_skills
    # გასაღებების სახელები კონტრაქტია: frontend ზუსტად "known"-ს ელოდება.
    return {"skill": name, "known": result}


@router.get("/{name}/level")
def get_skill_level(
    name: str,
    levels: Annotated[dict[str, int], Depends(get_my_skill_level)],
) -> dict:
    key = name.lower()
    if key not in levels:
        raise HTTPException(status_code=404, detail=f"Skill not found: {name}")
    return {"skill": name, "level": levels[key]}
