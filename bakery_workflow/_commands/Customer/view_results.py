"""Display cached Pinterest search results."""

import fastworkflow
from fastworkflow.train.generate_synthetic import generate_diverse_utterances
from pydantic import BaseModel, Field

from ...application.customer import Customer


class Signature:
    class Input(BaseModel):
        pass  # No input parameters

    class Output(BaseModel):
        success: bool = Field(description="Whether results are available")
        query: str = Field(description="Original search query")
        image_urls: list[str] = Field(description="List of Pinterest image URLs")
        total_count: int = Field(description="Total number of results")
        message: str = Field(description="Status message")

    plain_utterances = [
        "Show me the search results",
        "Display the cake options",
        "What designs did you find?"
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

        if not customer.has_search_results():
            return Signature.Output(
                success=False,
                query="",
                image_urls=[],
                total_count=0,
                message="No search results available. Please search for cakes first."
            )

        results = customer.get_search_results()

        return Signature.Output(
            success=True,
            query=results.query,
            image_urls=results.image_urls,
            total_count=results.total_count,
            message=f"Found {results.total_count} designs for: {results.query}"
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
