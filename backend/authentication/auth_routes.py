from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from database.session import get_db

from database.models.employee import Employee

from authentication.hashing import (
    hash_password,
    verify_password
)

from authentication.jwt_handler import (
    create_access_token
)
from fastapi.security import OAuth2PasswordRequestForm
router = APIRouter()

#Sign up API
@router.post("/signup")
def signup(
    email: str,
    password: str,
    role: str,
    db: Session = Depends(get_db)
):

    existing_user = db.query(Employee).filter(
        Employee.Email == email
    ).first()

    if existing_user:

        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    hashed_password = hash_password(password)

    new_user = Employee(
        Email=email,
        Password=hashed_password,
        Role=role
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return {
        "message": "User registered successfully"
    }

#Login API
@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    user = db.query(Employee).filter(
        Employee.Email == form_data.username
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    password_valid = verify_password(
        form_data.password,
        user.Password
    )

    if not password_valid:
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    access_token = create_access_token(
        data={
            "sub": user.Email,
            "role": user.Role
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }