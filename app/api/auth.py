from fastapi import APIRouter, Depends, HTTPException, status, Request, Form, Query
from fastapi.responses import RedirectResponse, HTMLResponse
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.templating import Jinja2Templates
from datetime import timedelta
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from .. import schemas, models
from ..database import get_db
from ..utils import (
    create_password_hash, authenticate_user,
    create_access_token, get_current_user
)
from dotenv import load_dotenv
import os

load_dotenv()

ACCESS_TOKEN_EXPIRES_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRES_MINUTES", 30))

router = APIRouter(prefix="/auth", tags=["auth"])
templates = Jinja2Templates(directory="app/templates")


# ─── Login ────────────────────────────────────────────────────────────────────

@router.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse(request=request, name="login.html")



@router.post("/login")
async def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Annotated[AsyncSession, Depends(get_db)],
    request: Request
):
    # Authenticate against the users (patient) table
    user = await authenticate_user(db, form_data.username, form_data.password)
    if not user:
        # Return back to login page with error
        return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={"error": "Invalid username or password"},
        status_code=status.HTTP_401_UNAUTHORIZED
    )

    access_token = create_access_token(
        {"sub": user.username},
        timedelta(minutes=ACCESS_TOKEN_EXPIRES_MINUTES)
    )

    response = RedirectResponse("/dashboard", status_code=303)
    response.set_cookie(
        key="access_token",
        value=f"Bearer {access_token}",
        httponly=True,      # JS cannot read this cookie — security best practice
        samesite="lax"
    )
    return response


# ─── Register (Patient) ───────────────────────────────────────────────────────

@router.get("/register", response_class=HTMLResponse)
def register_page(request: Request):
    return templates.TemplateResponse(request=request, name="register.html")


@router.post("/register/email")
async def register_check_email(
    email_model: Annotated[schemas.register.RegisterEmail, Form()],
    db: Annotated[AsyncSession, Depends(get_db)]
):
    # Check if email is already taken
    existing = (await db.scalars(
        select(models.user.User.email).where(models.user.User.email == email_model.email)
    )).one_or_none()

    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")

    return RedirectResponse(
        f"/auth/register/details?email={email_model.email}",
        status_code=status.HTTP_303_SEE_OTHER
    )


@router.get("/register/details", response_class=HTMLResponse)
def register_details_page(request: Request, email: Annotated[str, Query(...)]):
    return templates.TemplateResponse(request=request, name="register.html", context={"email": email, "step": 2})


@router.post("/register/details")
async def register_submit(
    email: Annotated[str, Query(...)],
    data: Annotated[schemas.register.RegisterUser, Form()],
    db: Annotated[AsyncSession, Depends(get_db)]
):
    # Check username uniqueness
    existing_username = (await db.scalars(
        select(models.user.User.username).where(models.user.User.username == data.username)
    )).one_or_none()

    if existing_username:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Username already taken")

    # Hash password and create new user
    new_user = models.user.User(
        name=data.name,
        username=data.username,
        email=email,
        password=create_password_hash(data.password)   # Never store plain passwords!
    )
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)

    # Issue access token and redirect to dashboard
    access_token = create_access_token(
        {"sub": new_user.username},
        timedelta(minutes=ACCESS_TOKEN_EXPIRES_MINUTES)
    )
    response = RedirectResponse("/dashboard", status_code=303)
    response.set_cookie(key="access_token", value=f"Bearer {access_token}", httponly=True, samesite="lax")
    return response


# ─── Logout ───────────────────────────────────────────────────────────────────

@router.get("/logout")
def logout():
    response = RedirectResponse("/auth/login", status_code=303)
    response.delete_cookie("access_token")   # Clear the session cookie
    return response