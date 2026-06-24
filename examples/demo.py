import json

from app.services.pipeline import execute_pipeline, format_result

task = "Running shoes for athletes"
result = execute_pipeline(task)

print(json.dumps(format_result(result, task), indent=2))
