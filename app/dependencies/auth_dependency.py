from fastapi.security import HTTPBearer
from fastapi import Request,HTTPException,status
from fastapi.security.http import HTTPAuthorizationCredentials
from app.utils.jwt_helper import decode_token



class TokenBearer(HTTPBearer):

    def __init__(self,auto_error=True):
        super().__init__(auto_error=auto_error)

    async def __call__(self, request:Request)->HTTPAuthorizationCredentials | None:
        creds= await super().__call__(request)
        token=creds.credentials
        
        token_data=decode_token(token)

        if not token_data:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Invalid or Expired Token")

        self.verify_token_data(token_data)


        return token_data



    def verify_token_data(self,token_data):
        raise NotImplementedError("Please Override this method in child class")
    



class AccessTokenBearer(TokenBearer):
    def verify_token_data(self, token_data:dict)->None:
        if token_data and token_data["refresh"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Please Provide an Access token"
            )

class RefreshTokenBearer(TokenBearer):
    def verify_token_data(self, token_data:dict)->None:
        if token_data and not token_data["refresh"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Please Provide Refresh Token"
            )