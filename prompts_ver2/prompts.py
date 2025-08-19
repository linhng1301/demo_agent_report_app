import yaml, os

module_dir = os.path.dirname(os.path.abspath(__file__))

def load_prompt(file_name: str) -> dict:
    with open(os.path.join(module_dir, file_name), "r", encoding="utf-8") as f:
        return yaml.safe_load(f)
    
## Usage
core_role_prompt = load_prompt("core_role.yml")
sql_prompt = load_prompt("sql_prompt.yml")
chart_prompt = load_prompt("chart_prompt.yml")
commentary_prompt = load_prompt("commentary_prompt.yml")