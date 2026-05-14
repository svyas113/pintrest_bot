"""Context navigation for Customer."""

from ...application.bakery_manager import BakeryManager
from ...application.customer import Customer


class Context:
    @classmethod
    def get_parent(cls, command_context_object: Customer) -> BakeryManager:
        """Navigate from Customer to parent BakeryManager."""
        return command_context_object.bakery_manager
