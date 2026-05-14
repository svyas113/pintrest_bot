"""Search Pinterest for cake designs using pinscrape."""

import fastworkflow
import os
from fastworkflow.train.generate_synthetic import generate_diverse_utterances
from pydantic import BaseModel, Field

from ...application.customer import Customer

# PinScrape integration
try:
    from pinscrape import Pinterest
    PINSCRAPE_AVAILABLE = True
except ImportError:
    PINSCRAPE_AVAILABLE = False


class Signature:
    class Input(BaseModel):
        occasion: str = Field(
            description="The occasion for the cake",
            examples=['birthday', 'wedding', 'anniversary', 'graduation'],
            default="birthday"
        )
        flavor: str = Field(
            description="Desired cake flavor",
            examples=['chocolate', 'vanilla', 'red velvet', 'strawberry'],
            default="vanilla"
        )
        design_style: str = Field(
            description="Design style or theme",
            examples=['transformer', 'princess', 'floral', 'modern', 'elegant'],
        )
        max_results: int = Field(
            default=10,
            description="Maximum number of Pinterest images to fetch",
            ge=1,
            le=50
        )

    class Output(BaseModel):
        success: bool = Field(description="Whether search was successful")
        query: str = Field(description="Search query used")
        result_count: int = Field(description="Number of images found")
        message: str = Field(description="Result message")
        images: list[str] = Field(description="List of image URLs", default=[])

    plain_utterances = [
        "I need a chocolate transformer cake for a birthday",
        "Looking for a princess themed vanilla cake for a wedding",
        "Want an elegant red velvet cake for an anniversary",
        "My friend is a huge fan of transformers movie can you suggest a few cakes themed like transformers",
        "suggest a few cakes themed like transformers",
        "suggest a few cakes like transformers"
    ]

    @staticmethod
    def generate_utterances(workflow: fastworkflow.Workflow, command_name: str) -> list[str]:
        return [
            command_name.split('/')[-1].lower().replace('_', ' ')
        ] + generate_diverse_utterances(Signature.plain_utterances, command_name)


class ResponseGenerator:
    def _process_command(
        self,
        workflow: fastworkflow.Workflow,
        input: Signature.Input
    ) -> Signature.Output:
        customer: Customer = workflow.command_context_for_response_generation

        # Check if pinscrape is available
        if not PINSCRAPE_AVAILABLE:
            return Signature.Output(
                success=False,
                query="",
                result_count=0,
                message="PinScrape library not installed. Run: pip install pinscrape"
            )

        # Set requirements
        customer.set_requirements(
            occasion=input.occasion,
            flavor=input.flavor,
            design_style=input.design_style,
            additional_notes=None
        )

        # Build search query from requirements
        query = customer.build_search_query()

        try:
            # Execute Pinterest search
            print(f"[DEBUG] Searching Pinterest with query: {query}, max_images: {input.max_results}")
            
            pinterest = Pinterest()
            image_urls = pinterest.search(query, page_size=input.max_results)

            print(f"[DEBUG] Extracted {len(image_urls)} image URLs")

            # Store results in customer object
            image_urls_str = [str(url) for url in image_urls]
            customer.store_search_results(query, image_urls_str)

            # Create session-specific folder
            session_id = workflow.context.get('channel_id', 'default_session')
            output_folder = f"/home/shivam/pintrest_bot/pinterest_cache/{session_id}"

            # Download images
            pinterest.download(url_list=image_urls, number_of_workers=5, output_folder=output_folder)
            
            # Create the list of downloaded files
            downloaded_files = [f"{session_id}/{str(url).split('/')[-1]}" for url in image_urls]

            return Signature.Output(
                success=True,
                query=query,
                result_count=len(image_urls_str),
                message=f"Found and downloaded {len(image_urls_str)} cake designs for: {query}",
                images=downloaded_files
            )

        except Exception as e:
            import traceback
            print(f"[ERROR] Pinterest search exception: {str(e)}")
            traceback.print_exc()
            return Signature.Output(
                success=False,
                query=query,
                result_count=0,
                message=f"Pinterest search failed: {str(e)}"
            )

    def __call__(
        self,
        workflow: fastworkflow.Workflow,
        command: str,
        command_parameters: Signature.Input
    ) -> fastworkflow.CommandOutput:
        output = self._process_command(workflow, command_parameters)

        response = f"Response: {output.model_dump_json()}"

        return fastworkflow.CommandOutput(
            workflow_id=workflow.id,
            command_responses=[
                fastworkflow.CommandResponse(response=response)
            ]
        )
