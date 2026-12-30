"""Deny-by-default authorization with an audit trail."""

from dataclasses import dataclass, field

from forge.core.errors import PermissionDenied
from forge.security.audit import AuditLog


@dataclass(frozen=True)
class Actor:
    """Who is acting, and what it may do."""

    name: str
    allowed: frozenset[str] = field(default_factory=frozenset)
    needs_confirmation: frozenset[str] = field(default_factory=frozenset)


class Authorizer:
    def __init__(self, audit: AuditLog) -> None:
        self._audit = audit

    def authorize(self, actor: Actor, action: str, target: str, confirmed: bool = False) -> None:
        """Record the decision, then raise PermissionDenied if the action is refused."""
        if action not in actor.allowed:
            reason = "not granted"
        elif action in actor.needs_confirmation and not confirmed:
            reason = "confirmation required"
        else:
            self._audit.record(actor.name, action, target, "allowed")
            return
        self._audit.record(actor.name, action, target, f"denied: {reason}")
        raise PermissionDenied(f"{actor.name} cannot {action}: {reason}")
