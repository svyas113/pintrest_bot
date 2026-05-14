"""Initialize BakeryManager as root command context."""

import fastworkflow
from ..application.bakery_manager import BakeryManager


class ResponseGenerator:
    """Initialize BakeryManager as root command context."""

    def __call__(
        self,
        workflow: fastworkflow.Workflow,
        command: str
    ) -> fastworkflow.CommandOutput:
        # Set root context
        workflow.root_command_context = BakeryManager()

        response = (
            "Welcome to the Bakery Cake Recommendation System! "
            "I can help you find the perfect cake design on Pinterest. "
            "Let's start by creating your customer profile."
        )

        return fastworkflow.CommandOutput(
            workflow_id=workflow.id,
            command_responses=[
                fastworkflow.CommandResponse(response=response)
            ]
        )
