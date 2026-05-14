"""Allow customer to select a cake design by index."""

import fastworkflow
from fastworkflow.train.generate_synthetic import generate_diverse_utterances
from pydantic import BaseModel, Field

from ...application.customer import Customer


class Signature:
    class Input(BaseModel):
        design_index: int = Field(
            description="Index of the design to select (0-based)",
            ge=0
        )

    class Output(BaseModel):
        success: bool = Field(description="Whether selection was successful")
        selected_url: str = Field(description="URL of selected design")
        message: str = Field(description="Confirmation message")

    plain_utterances = [
        "I'll take design number 3",
        "Select the 5th cake design",
        "Choose option 0"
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
                selected_url="",
                message="No search results available. Please search for cakes first."
            )

        try:
            selected_url = customer.select_design(input.design_index)

            return Signature.Output(
                success=True,
                selected_url=selected_url,
                message=f"Design {input.design_index} selected successfully!"
            )

        except ValueError as e:
            return Signature.Output(
                success=False,
                selected_url="",
                message=str(e)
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
