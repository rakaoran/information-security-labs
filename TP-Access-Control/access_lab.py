"""Small, side effect free access-control policy experiments."""

from dataclasses import dataclass
from datetime import time

LEVELS = {"public": 0, "confidential": 1, "secret": 2}


@dataclass(frozen=True)
class Principal:
    name: str
    group: str
    clearance: str
    department: str
    roles: frozenset[str]


@dataclass(frozen=True)
class Resource:
    name: str
    owner: str
    group: str
    mode: int
    label: str
    department: str


def dac(user: Principal, resource: Resource, action: str) -> bool:
    """Evaluate Unix file bits; directory traversal is a separate check."""
    if action not in {"read", "write", "execute"}:
        raise ValueError(action)
    shift = 6 if user.name == resource.owner else 3 if user.group == resource.group else 0
    bit = {"read": 4, "write": 2, "execute": 1}[action]
    return bool((resource.mode >> shift) & bit)


def mac(user: Principal, resource: Resource, action: str) -> bool:
    """Bell-LaPadula: no read up, no write down."""
    subject, obj = LEVELS[user.clearance], LEVELS[resource.label]
    if action == "read":
        return subject >= obj
    if action == "write":
        return subject <= obj
    raise ValueError(action)


ROLE_RIGHTS = {
    "developer": {"source": {"read", "write"}, "reports": {"read"}},
    "viewer": {"reports": {"read"}},
    "administrator": {"source": {"read", "write"}, "reports": {"read", "write"}},
}


def rbac(user: Principal, area: str, action: str) -> bool:
    return any(action in ROLE_RIGHTS.get(role, {}).get(area, set()) for role in user.roles)


def abac(user: Principal, resource: Resource, action: str, when: time) -> bool:
    return (
        action == "read"
        and user.department == resource.department
        and LEVELS[user.clearance] >= LEVELS[resource.label]
        and time(9) <= when <= time(18)
    )


if __name__ == "__main__":
    alice = Principal("alice", "finance", "secret", "Finance", frozenset({"developer"}))
    report = Resource("payroll", "alice", "finance", 0o640, "confidential", "Finance")
    for action in ("read", "write"):
        print(action, {"DAC": dac(alice, report, action), "MAC": mac(alice, report, action),
                       "RBAC": rbac(alice, "reports", action),
                       "ABAC": abac(alice, report, action, time(14))})
