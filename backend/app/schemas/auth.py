"""
Authentication schemas
认证相关的 Pydantic 模型
"""
from typing import Optional, List
from pydantic import BaseModel, EmailStr, Field


class LoginRequest(BaseModel):
    """Login request"""

    username: str = Field(..., description="用户名或邮箱")
    password: str = Field(..., min_length=6, description="密码")

    class Config:
        json_schema_extra = {
            "example": {
                "username": "admin",
                "password": "admin123",
            }
        }


class TokenResponse(BaseModel):
    """Token response"""

    access_token: str = Field(..., description="访问令牌")
    refresh_token: Optional[str] = Field(None, description="刷新令牌")
    token_type: str = Field(default="bearer", description="令牌类型")
    expires_in: int = Field(..., description="过期时间(秒)")

    class Config:
        json_schema_extra = {
            "example": {
                "access_token": "eyJhbGc...",
                "refresh_token": "eyJhbGc...",
                "token_type": "bearer",
                "expires_in": 1800,
            }
        }


class RefreshTokenRequest(BaseModel):
    """Refresh token request"""

    refresh_token: str = Field(..., description="刷新令牌")


class UserRegisterRequest(BaseModel):
    """User registration request"""

    username: str = Field(..., min_length=3, max_length=50, description="用户名")
    email: EmailStr = Field(..., description="邮箱")
    password: str = Field(..., min_length=6, description="密码")
    full_name: Optional[str] = Field(None, max_length=100, description="全名")
    phone: Optional[str] = Field(None, max_length=20, description="手机号")
    org_code: str = Field(..., description="组织编码")

    class Config:
        json_schema_extra = {
            "example": {
                "username": "zhangsan",
                "email": "zhangsan@example.com",
                "password": "password123",
                "full_name": "张三",
                "phone": "13800138000",
                "org_code": "ORG001",
            }
        }


class UserResponse(BaseModel):
    """User response"""

    id: int
    username: str
    email: str
    full_name: Optional[str] = None
    phone: Optional[str] = None
    is_active: bool
    is_superuser: bool
    org_id: int
    roles: List[str] = Field(default_factory=list, description="角色列表")
    permissions: List[str] = Field(default_factory=list, description="权限列表")

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": 1,
                "username": "admin",
                "email": "admin@example.com",
                "full_name": "管理员",
                "phone": "13800138000",
                "is_active": True,
                "is_superuser": True,
                "org_id": 1,
                "roles": ["admin", "user"],
                "permissions": ["user:read", "user:write", "report:read"],
            }
        }


class ChangePasswordRequest(BaseModel):
    """Change password request"""

    old_password: str = Field(..., description="旧密码")
    new_password: str = Field(..., min_length=6, description="新密码")


class ResetPasswordRequest(BaseModel):
    """Reset password request"""

    email: EmailStr = Field(..., description="邮箱")


class VerifyTokenRequest(BaseModel):
    """Verify token request"""

    token: str = Field(..., description="令牌")
