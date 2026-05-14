"""List all customers in the bakery system."""

import fastworkflow
from fastworkflow.train.generate_synthetic import generate_diverse_utterances
from pydantic import BaseModel, Field

from ...application.bakery_manager import BakeryManager


class Signature:
    class Input(BaseModel):
        pass  # No input parameters

    class Output(BaseModel):
        customer_names: list[str] = Field(description="List of customer names")

    plain_utterances = [
        "Show me all customers",
        "List customer profiles",
        "Who are the customers?"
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
        bakery: BakeryManager = workflow.command_context_for_response_generation
        return Signature.Output(customer_names=bakery.list_customer_names())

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
