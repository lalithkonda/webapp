import logging
from typing import Any, Dict, List, Optional

from common.BaseTask import BaseTask

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)


class BaseWorkflow:
    def __init__(
        self,
        workflow_name: str,
        task_list: List[BaseTask],
        error_handler_task: Optional[BaseTask] = None,
    ) -> None:
        self.workflow_name = workflow_name
        self.task_list = task_list or []
        self.error_handler_task = error_handler_task

    async def execute(
        self,
        task_context: Dict[str, Any],
        global_context: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Execute tasks sequentially. If an exception occurs, invoke the optional
        error handler task. Always returns task_context (possibly augmented).
        """
        log.info(f"Starting workflow: {self.workflow_name}")

        if global_context is None:
            global_context = {}

        current_task: Optional[BaseTask] = None

        try:
            for task in self.task_list:
                log.info(f"Executing task: {task.task_name}")
                current_task = task

                result = await task.execute(global_context, task_context)

                # Record the result into the context via task helper
                task.set_last_return_value(task_context, result)

                log.info(f"Task {task.task_name} completed with result: {result}")

        except Exception as e:
            if current_task is not None:
                log.error(f"Error in task {current_task.task_name}: {e}", exc_info=True)
            else:
                log.error(f"Error before starting any task: {e}", exc_info=True)

            if self.error_handler_task is not None:
                log.info(
                    f"Executing error handler task: {self.error_handler_task.task_name}"
                )
                # provide details for the handler
                task_context["error"] = str(e)
                task_context["exception_task"] = getattr(
                    current_task, "task_name", None
                )
                await self.error_handler_task.execute(global_context, task_context)
            else:
                log.error("No error handler task defined.")

        
        return task_context
