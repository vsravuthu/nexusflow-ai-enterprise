from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class Role(str, Enum):
    OWNER = "owner"
    ADMIN = "admin"
    ADVISOR = "advisor"
    ANALYST = "analyst"
    VIEWER = "viewer"


@dataclass(frozen=True)
class Principal:
    user_id: str
    tenant_id: str
    role: Role


PERMISSIONS = {
    Role.OWNER: {"lead:read", "lead:write", "analytics:read", "user:admin", "workflow:admin"},
    Role.ADMIN: {"lead:read", "lead:write", "analytics:read", "workflow:admin"},
    Role.ADVISOR: {"lead:read", "lead:write", "analytics:read"},
    Role.ANALYST: {"lead:read", "analytics:read"},
    Role.VIEWER: {"lead:read"},
}


def can_access_tenant(principal: Principal, tenant_id: str) -> bool:
    return principal.tenant_id == tenant_id


def has_permission(principal: Principal, permission: str, tenant_id: str) -> bool:
    if not can_access_tenant(principal, tenant_id):
        return False
    return permission in PERMISSIONS.get(principal.role, set())
