import importlib.util
import requests
from pathlib import Path


API_URL = "http://localhost:5209/api/validation"
DAG_FILE = Path("dags/example_dag.py")


def load_dag_file(file_path):
    spec = importlib.util.spec_from_file_location("dag_module", file_path)
    dag_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(dag_module)
    return dag_module


def validate_dag(dag_module):
    errors = []

    if not hasattr(dag_module, "DAG_ID"):
        errors.append("DAG_ID mangler i workflow-filen.")

    if not hasattr(dag_module, "tasks"):
        errors.append("Tasks mangler i workflow-filen.")

    if not hasattr(dag_module, "dependencies"):
        errors.append("Dependencies mangler i workflow-filen.")

    if hasattr(dag_module, "tasks") and hasattr(dag_module, "dependencies"):
        tasks = dag_module.tasks
        dependencies = dag_module.dependencies

        if len(tasks) == 0:
            errors.append("Workflowet indeholder ingen tasks.")

        for task, next_tasks in dependencies.items():
            if task not in tasks:
                errors.append(f"Task '{task}' findes ikke i tasks-listen.")

            for next_task in next_tasks:
                if next_task not in tasks:
                    errors.append(f"Dependency '{next_task}' findes ikke i tasks-listen.")

    workflow_name = getattr(dag_module, "DAG_ID", "unknown_workflow")

    if errors:
        return {
            "workflowName": workflow_name,
            "status": "Invalid",
            "message": " | ".join(errors)
        }

    return {
        "workflowName": workflow_name,
        "status": "Valid",
        "message": "Workflow blev valideret uden fejl."
    }


dag_module = load_dag_file(DAG_FILE)
validation_result = validate_dag(dag_module)

response = requests.post(API_URL, json=validation_result)

print("Validation Result:", validation_result)
print("Status Code:", response.status_code)
print("API Response:", response.json())