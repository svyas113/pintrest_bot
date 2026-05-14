"""
BakeryManager - Root context for the bakery recommendation system.
Manages customer lifecycle and coordinates the workflow.
"""

from typing import Dict, Optional, List
from .customer import Customer


class BakeryManager:
    """
    Root context managing the bakery recommendation system.
    Handles customer lifecycle and Pinterest search coordination.
    """

    def __init__(self):
        self.customers: Dict[str, Customer] = {}
        self.current_customer: Optional[Customer] = None

    def create_customer(self, customer_name: str) -> Customer:
        """Create a new customer and return the instance."""
        if customer_name in self.customers:
            raise ValueError(f"Customer {customer_name} already exists")

        customer = Customer(bakery_manager=self, name=customer_name)
        self.customers[customer_name] = customer
        return customer

    def get_customer(self, customer_name: str) -> Optional[Customer]:
        """Retrieve an existing customer by name."""
        return self.customers.get(customer_name)

    def list_customer_names(self) -> List[str]:
        """Return list of all customer names."""
        return list(self.customers.keys())

    def set_current_customer(self, customer: Customer) -> None:
        """Set the active customer context."""
        self.current_customer = customer
