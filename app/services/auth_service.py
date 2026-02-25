from app.repositories.user_repository import UserRepository
from app.Core.security import hash_password, verify_password, create_access_token
from app.models.users import User

class AuthService:
    def __init__(self,repo:UserRepository):
       self._repo = repo
        
   

    def signup(self,db, data):
        user = User(
            username=data.username,
            email=data.email,
            password=hash_password(data.password),
            role="user"
        )
        return self._repo.create( user)

    def login(self,db, data):
        user = self._repo.get_by_email(data.email)
        if not user or not verify_password(data.password, user.password):
            return None
        return create_access_token({"user_id": user.id, "role": user.role})
