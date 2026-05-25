from packages.nexusflow_core.security import Principal, Role, can_access_tenant, has_permission


def test_tenant_isolation_blocks_cross_tenant_access():
    principal = Principal(user_id="u1", tenant_id="tenant_a", role=Role.ADMIN)
    assert can_access_tenant(principal, "tenant_b") is False
    assert has_permission(principal, "lead:read", "tenant_b") is False


def test_admin_can_manage_workflows_inside_same_tenant():
    principal = Principal(user_id="u1", tenant_id="tenant_a", role=Role.ADMIN)
    assert has_permission(principal, "workflow:admin", "tenant_a") is True


def test_viewer_cannot_write_leads():
    principal = Principal(user_id="u1", tenant_id="tenant_a", role=Role.VIEWER)
    assert has_permission(principal, "lead:write", "tenant_a") is False
