from fastapi import APIRouter,Depends,HTTPException,status
from datetime import datetime
from app.schemas.auth_schema import UserLogin,UserRegistration,UserOut
from sqlalchemy.ext.asyncio import AsyncSession
from app.config.database import get_session
from app.services.auth_service import AuthServices
from app.dependencies.auth_dependency import RefreshTokenBearer
router=APIRouter()

auth_services=AuthServices()
@router.post("/user-registration",response_model=UserOut)
async def user_registration(user_data:UserRegistration,session:AsyncSession=Depends(get_session)):
    new_user=await auth_services.user_register(user_data,session)
    print(new_user)
    return new_user


@router.post("/user-login")
async def user_login(login_data:UserLogin,session:AsyncSession=Depends(get_session)):
    token = await auth_services.login_user(login_data,session)
    return token

@router.post("/refresh-token")
async def refresh_token(token_details:dict=Depends(RefreshTokenBearer())):
    expiry_timestamp=token_details["exp"]

    if datetime.fromtimestamp(expiry_timestamp) > datetime.now():
        new_access_token=