# Pydantic: Data validation for API receiving and sending

class TaskStatus(str, Enum):

       pending= "pending"

       in_progress="in_progress"

       completed="completed"

motor :Async

Asynch: all request will together flowing (parallel)

Synchronous : one request complete then another request will go, time consuming (Sequential)