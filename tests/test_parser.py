import tempfile
from yark.parser import load_structure

def create_tmp_yaml_file(content: str) -> str:
    tmpfile = tempfile.NamedTemporaryFile(mode='w', suffix='.yaml', delete=False)
    tmpfile.write(content)
    tmpfile.flush()
    tmpfile.close()
    return tmpfile.name
path = create_tmp_yaml_file("""
project/:
  - src/:
      module/:
        - __init__.py
        - utils.py
  - README.md
  - pyproject.toml
""")

def test_load_structure_valid_yaml():
    yaml_str = """
              project/:
                - src/:
                    module/:
                      - __init__.py
                      - utils.py
                - README.md
                - pyproject.toml
              """
    yaml_file = create_tmp_yaml_file(yaml_str)
    result = load_structure(yaml_file)

    assert isinstance(result, dict)
    assert "project/" in result

def test_empty_yaml_file():
    ...
def test_yaml_root_not_dict():
    ...
def test_key_missing_trailing_slash():
    ...
def test_invalid_folder_value_type():
    ...