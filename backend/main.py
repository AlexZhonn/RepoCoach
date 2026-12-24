from litellm import completion
from typing import List, Dict
import os
def generate_response(messages: List[Dict]) -> str:
    response = completion(
        model = "openai/gpt-4o",
        message = messages,
    ) 
    return response.choices[0].message.content

def list_files_in_a_directory(path: str) -> List[str]:
    return os.listdir(path)

def read_file(file_name: str) -> str:
    try:
        with open(file_name, 'r') as file:
            return file.read()
    except FileNotFoundError:
        return f"Error: {file_name} not found"
    except Exception as e:
        return f"Error: {str(e)}"

tools_function = {
    list_files_in_a_directory, read_file
}

tools = {
    {
    "type": "function",
    "function": {
        "name": "list_file_in_a_directory",
        "description": "list files in a directory",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string"}
            },
            "required": ["path"]
        }
    }
    },
    {
    "type": "function",
    "function": {
        "name": "read_file",
        "description": "Reads the content of a specified file.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_name": {"type": "string"}
            },
            "required": ["file_name"]
        }
    }
    }

}



iteration = 0
max_iteration = 10

agent_rules = [{
    'role': "system",
    "content" : """
    """
}]

while iteration < max_iteration:
    response = generate_response(message)

