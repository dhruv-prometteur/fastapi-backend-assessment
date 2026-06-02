from fastapi import Depends,HTTPException,status
from fastapi.responses import JSONResponse
from sqlmodel import select
from sqlalchemy import and_,or_
from sqlalchemy.ext.asyncio import AsyncSession
from app.config.models.user_model import User
from app.schemas.auth_schema import UserRegistration,UserLogin
from app.utils.jwt_helper import hash_password,verify_password,create_access_token
from datetime import datetime

class AuthServices:
        
    async def get_user_by_phone_or_email(self,session:AsyncSession,phone:str=None,email:str=None):
        if phone:
            statement=select(User).where(User.phone==phone)
        elif email:
            statement=select(User).where(User.email==email)
        result=await session.execute(statement)
        user=result.scalar_one_or_none()
        return user

    async def username_exist(self,username:str,session:AsyncSession):
        statement=select(User).where(User.username==username)
        result=await session.execute(statement)
        user=result.scalar_one_or_none()
        if user:
            return True
        else:
            return False   

    async def user_exist(self,identifier:dict,session:AsyncSession):
        """ this function will check either user exist or not.
            here identifier is a dictionary and it expect either phone or email key.
            do not pass empty dictionary.
        """
        user=None
        if len(identifier)==0:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="identifieer has atleast one key either Phone or Email")
        if identifier.get("phone"):
            user=await self.get_user_by_phone_or_email(session,phone=identifier["phone"])
            if user:
                return user.phone
        if identifier.get("email"):
            user=await self.get_user_by_phone_or_email(session,email=identifier["email"])
            if user:
                return user.email
        if not user:
            return False
        

    async def user_register(self,user_data:UserRegistration,session:AsyncSession):
        user_data=user_data.model_dump()
        user_data.pop("confirm_password")
        user_identifier={"phone":user_data["phone"],"email":user_data["email"]}
        user=await self.username_exist(user_data["username"],session)
        if user:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=f"username {user_data['username']}  already exist")
        user=await self.user_exist(user_identifier,session)
        if user:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=f"user already exist with {user}")
        
        try: 
            user_data["password"]=hash_password(user_data["password"])
            new_user=User(**user_data)
            session.add(new_user)
            await session.commit()
            await session.refresh(new_user)
            return new_user
        except Exception as e:
            print(e)
            await session.rollback()
            return {}
            
         
    
    async def login_user(self,login_data:UserLogin,session:AsyncSession):
        login_data=login_data.model_dump()
        if login_data["phone"]:
            statement=select(User).where(and_(User.phone==login_data["phone"]))
        
        if login_data["email"]:
            statement=select(User).where(and_(User.email==login_data["email"]))

        result=await session.execute(statement)
        user=result.scalar_one_or_none()
        if user and verify_password(login_data["password"],user.password):
            payload={
                "uid":str(user.uid),
                "email":user.email,
                "phone":user.phone,
                "role":user.role
            }
            access_token=create_access_token(payload)
            return JSONResponse(
                content={
                    "message":"Login Successfull",
                    "access_token":access_token
            }
            )
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid Credentials")
        
          

        
    async def token_refresh(token_data:dict):
        expiry=token_data["exp"]

        if datetime.fromtimestamp(expiry) > datetime.now():
            new_access_token=create_access_token()

    


        
