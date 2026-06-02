from datetime import date
from typing import Optional
from pydantic import field_validator,model_validator,EmailStr,BaseModel
import uuid

class UserRegistration(BaseModel):
    first_name:str
    last_name:str
    username:str
    email:EmailStr
    phone:str
    role:str
    dob:date
    password:str
    confirm_password:str
    profile_img:str=None

    @field_validator("phone")
    @classmethod
    def check_phone(clas,v):
        if any(char.isalpha() for char in v):
            raise ValueError("phone can not be include alphabets")
        if len(v)!=10:
            raise ValueError("phone number must be 10 digits")
        return v
    
    @field_validator("confirm_password")
    @classmethod
    def check_password(cls,v,values):
        if "password" in values.data and v != values.data["password"]:
            raise ValueError("password and confirm password must be same")
        return v
    
    @field_validator("username")
    @classmethod
    def check_username(cls,v):
        if len(v) < 5:
            raise ValueError("username length must be 5 or greater than 5")
        if any(not char.isalnum for char in v):
            raise ValueError("username can not contain special character")
        return v
    
class UserOut(BaseModel):
    uid:uuid.UUID
    first_name:str
    last_name:str
    username:str
    email:EmailStr
    role:str
    phone:str
    dob:date
    profile_img:str=None

class UserLogin(BaseModel):
    email:Optional[EmailStr]=None
    phone:Optional[str]=None
    password:str

    @model_validator(mode="after")
    def check_identifier(self):
        if not self.phone and not self.email:
            raise ValueError("Either phone or email must be provided")
        if self.phone and self.email:
            raise ValueError("Provide Only one : Phone or Name")
        
        return self


    









