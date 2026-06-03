from datetime import datetime

DAG_ID = "example_dag"

tasks = [
    "extract_data",
    "transform_data",
    "load_data"
]

dependencies = {
    "extract_data": ["transform_data"],
    "transform_data": ["load_data"],
    "load_data": []
}