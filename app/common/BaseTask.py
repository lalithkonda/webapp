import logging
from abc import ABC, abstractmethod

log = logging.getLogger(__name__)
class BaseTask:
    Last_return_value = "Last_return_value"
    def __init__(self, task_name: str, task_props: dict = {}):
        self.task_name = task_name
        self.task_props = task_props
       
    @abstractmethod
    def execute(self, global_context, task_context):
        pass

    @staticmethod
    def set_last_return_value(task_context,return_value):
        task_context[BaseTask.Last_return_value] = return_value

    @staticmethod
    def get_last_return_value(task_context):
        return task_context.get(BaseTask.Last_return_value,None)
