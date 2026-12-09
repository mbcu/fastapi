from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/skills", tags=["skills"])

MY_SKILLS = {"python", "typescript", "docker"}
SKILL_LEVELS = {"python": 1, "typescript": 2, "docker": 2}


@router.get("/{name}")
def skills(name: str) -> dict:
    # lower() მომხმარებლის მონაცემზე: Python, PYTHON, python ერთნაირად ითვლება.
    result = name.lower() in MY_SKILLS
    # გასაღებების სახელები კონტრაქტია: frontend ზუსტად "known"-ს ელოდება.
    return {"skill": name, "known": result}


@router.get("/{name}/level")
def get_skill_level(name: str) -> dict:
    key = name.lower()
    if key not in SKILL_LEVELS:
        raise HTTPException(status_code=404, detail=f"Skill not found: {name}")
    return {"skill": name, "level": SKILL_LEVELS[key]}
