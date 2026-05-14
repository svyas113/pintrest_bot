"""Context navigation for BakeryManager."""

from ...application.bakery_manager import BakeryManager


class Context:
    @classmethod
    def get_parent(cls, command_context_object: BakeryManager) -> None:
        """BakeryManager is root context with no parent."""
        return None
