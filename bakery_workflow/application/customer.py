"""
Customer - Child context representing a customer's cake selection journey.
Handles requirement capture, Pinterest searches, and design selection.
"""

from __future__ import annotations
from typing import TYPE_CHECKING, Optional, List
from dataclasses import dataclass
from datetime import datetime

if TYPE_CHECKING:
    from .bakery_manager import BakeryManager


@dataclass
class CakeRequirement:
    """Customer's cake requirements."""
    occasion: str  # birthday, wedding, anniversary, graduation, etc.
    flavor: str    # chocolate, vanilla, red velvet, etc.
    design_style: str  # transformer, princess, floral, modern, etc.
    additional_notes: Optional[str] = None


@dataclass
class SearchResult:
    """Pinterest search result metadata."""
    query: str
    image_urls: List[str]
    timestamp: datetime
    total_count: int


class Customer:
    """
    Child context representing a customer's cake selection journey.
    Handles requirement capture, Pinterest searches, and design selection.
    """

    def __init__(self, bakery_manager: "BakeryManager", name: str):
        self.bakery_manager = bakery_manager
        self.name = name
        self.requirements: Optional[CakeRequirement] = None
        self.search_results: Optional[SearchResult] = None
        self.selected_design_url: Optional[str] = None
        self.selected_design_index: Optional[int] = None

    def set_requirements(
        self,
        occasion: str,
        flavor: str,
        design_style: str,
        additional_notes: Optional[str] = None
    ) -> None:
        """Store customer's cake requirements."""
        self.requirements = CakeRequirement(
            occasion=occasion,
            flavor=flavor,
            design_style=design_style,
            additional_notes=additional_notes
        )

    def has_requirements(self) -> bool:
        """Check if requirements have been submitted."""
        return self.requirements is not None

    def build_search_query(self) -> str:
        """Build Pinterest search query from requirements."""
        if not self.requirements:
            raise ValueError("Requirements not set")

        # Combine key terms for Pinterest search
        query_parts = [
            self.requirements.occasion,
            self.requirements.flavor,
            self.requirements.design_style,
            "cake"
        ]
        return " ".join(query_parts)

    def store_search_results(
        self,
        query: str,
        image_urls: List[str]
    ) -> None:
        """Cache Pinterest search results."""
        self.search_results = SearchResult(
            query=query,
            image_urls=image_urls,
            timestamp=datetime.now(),
            total_count=len(image_urls)
        )

    def has_search_results(self) -> bool:
        """Check if search results are available."""
        return self.search_results is not None and len(self.search_results.image_urls) > 0

    def get_search_results(self) -> Optional[SearchResult]:
        """Retrieve cached search results."""
        return self.search_results

    def select_design(self, index: int) -> str:
        """Mark a design as selected by index."""
        if not self.search_results:
            raise ValueError("No search results available")

        if index < 0 or index >= len(self.search_results.image_urls):
            raise ValueError(f"Invalid index {index}. Must be 0-{len(self.search_results.image_urls)-1}")

        self.selected_design_index = index
        self.selected_design_url = self.search_results.image_urls[index]
        return self.selected_design_url

    def has_selection(self) -> bool:
        """Check if customer has made a selection."""
        return self.selected_design_url is not None

    def clear_search_results(self) -> None:
        """Clear cached search results (for new search)."""
        self.search_results = None
        self.selected_design_url = None
        self.selected_design_index = None
