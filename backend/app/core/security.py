"""
Security utilities
安全工具类：JWT token、密码加密等
"""
from datetime import datetime, timedelta
from typing import Optional, Any
from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.config import settings
from app.core.logging import get_logger

logger = get_logger(__name__)

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def create_access_token(
    subject: str | Any,
    expires_delta: Optional[timedelta] = None,
    additional_claims: Optional[dict] = None,
) -> str:
    """
    Create JWT access token

    Args:
        subject: Token subject (usually user_id)
        expires_delta: Token expiration time delta
        additional_claims: Additional claims to include in token

    Returns:
        Encoded JWT token string

    Example:
        token = create_access_token(
            subject=str(user.id),
            additional_claims={
                "user_id": user.id,
                "org_id": user.org_id,
                "roles": ["admin", "user"],
            }
        )
    """
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(
            minutes=settings.access_token_expire_minutes
        )

    to_encode = {
        "exp": expire,
        "sub": str(subject),
        "iat": datetime.utcnow(),
    }

    # Add additional claims
    if additional_claims:
        to_encode.update(additional_claims)

    encoded_jwt = jwt.encode(
        to_encode,
        settings.secret_key,
        algorithm=settings.algorithm,
    )

    return encoded_jwt


def decode_access_token(token: str) -> Optional[dict]:
    """
    Decode and verify JWT access token

    Args:
        token: JWT token string

    Returns:
        Token payload dict or None if invalid

    Example:
        payload = decode_access_token(token)
        if payload:
            user_id = payload.get("user_id")
            org_id = payload.get("org_id")
    """
    try:
        payload = jwt.decode(
            token,
            settings.secret_key,
            algorithms=[settings.algorithm],
        )
        return payload
    except JWTError as e:
        logger.warning(f"JWT decode error: {e}")
        return None


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a password against a hash

    Args:
        plain_password: Plain text password
        hashed_password: Hashed password

    Returns:
        True if password matches, False otherwise

    Example:
        if verify_password(password, user.hashed_password):
            # Password is correct
            pass
    """
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """
    Hash a password

    Args:
        password: Plain text password

    Returns:
        Hashed password string

    Example:
        hashed = get_password_hash("my_secure_password")
        user.hashed_password = hashed
    """
    return pwd_context.hash(password)


def create_refresh_token(
    subject: str | Any,
    expires_delta: Optional[timedelta] = None,
) -> str:
    """
    Create JWT refresh token (longer expiration)

    Args:
        subject: Token subject (usually user_id)
        expires_delta: Token expiration time delta (default: 7 days)

    Returns:
        Encoded JWT refresh token string
    """
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(days=7)  # 7 days for refresh token

    to_encode = {
        "exp": expire,
        "sub": str(subject),
        "iat": datetime.utcnow(),
        "type": "refresh",
    }

    encoded_jwt = jwt.encode(
        to_encode,
        settings.secret_key,
        algorithm=settings.algorithm,
    )

    return encoded_jwt


def validate_refresh_token(token: str) -> Optional[dict]:
    """
    Validate refresh token

    Args:
        token: Refresh token string

    Returns:
        Token payload dict or None if invalid
    """
    payload = decode_access_token(token)

    if payload and payload.get("type") == "refresh":
        return payload

    return None
