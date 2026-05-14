"""Create a new customer and switch to Customer context."""

import fastworkflow
from fastworkflow.train.generate_synthetic import generate_diverse_utterances
from pydantic import BaseModel, Field

from ...application.bakery_manager import BakeryManager


class Signature:
    class Input(BaseModel):
        customer_name: str = Field(
            description="Name of the customer",
            examples=['John Smith', 'Sarah Johnson'],
            min_length=2,
            max_length=50
        )

    class Output(BaseModel):
        success: bool = Field(description="Whether customer was created")
        message: str = Field(description="Result message")

    plain_utterances = [
        "Create a customer profile for Alice",
        "Start a new session for Bob",
        "I'm Jane and I need help finding a cake"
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

        try:
            # Create customer and switch context
            customer = bakery.create_customer(input.customer_name)
            bakery.set_current_customer(customer)

            # Switch workflow context to customer
            workflow.current_command_context = customer

            return Signature.Output(
                success=True,
                message=f"Customer profile created for {input.customer_name}"
            )
        except ValueError as e:
            return Signature.Output(
                success=False,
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
