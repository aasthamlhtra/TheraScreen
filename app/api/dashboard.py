from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import Annotated
from ..database import get_db
from ..utils import get_current_user
from .. import schemas, models

router = APIRouter(prefix="/dashboard", tags=["dashboard"])
templates = Jinja2Templates(directory="app/templates")


@router.get("/", response_class=HTMLResponse)
async def dashboard(
    request: Request,
    current_user: Annotated[schemas.user.User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_db)]
):
    # Fetch the assigned therapist if one exists
    therapist = None
    if current_user.therapist_id:
        therapist = (await db.scalars(
            select(models.therapist.Therapist).where(
                models.therapist.Therapist.id == current_user.therapist_id
            )
        )).one_or_none()

    # Fetch upcoming sessions for the patient
    upcoming_sessions = (await db.scalars(
        select(models.session.Session).where(
            models.session.Session.patient_id == current_user.id,
            models.session.Session.status == "scheduled"
        ).order_by(models.session.Session.scheduled_at)
        .limit(5)
    )).all()

    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "user": current_user,
        "therapist": therapist,
        "sessions": upcoming_sessions,
    })