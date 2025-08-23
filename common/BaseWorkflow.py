import logging

log = logging.getLogger(__name__)

class BaseWorkflow:
    def __init__(self,task_context,global_context):
        self.task_context = task_context
        self.global_context = global_context