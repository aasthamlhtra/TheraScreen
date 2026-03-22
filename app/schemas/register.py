from pydantic import BaseModel, EmailStr


# Step 1 of registration — just the email
class RegisterEmail(BaseModel):
    email: EmailStr


# Step 2 — full patient details
class RegisterUser(BaseModel):
    name: str
    username: str
    password: str


# For therapist registration
class RegisterTherapist(BaseModel):
    name: str
    username: str
    password: str
    license_number: str