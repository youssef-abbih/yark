
# Yark

**Yark** is a simple, flexible, and powerful YAML-based directory scaffolding tool.  
It allows you to define your project structure in a clean YAML file and generate/update the directory and file tree accordingly.  
Ideal for bootstrapping projects with consistent layouts or managing complex folder hierarchies.


## Features

- Define project structures using intuitive YAML syntax
- Create and update directory and file trees based on YAML definitions
- Supports empty folders and files with contents
- CLI with commands for `create`, `update`, and `list` (scan existing structure)
- Dry-run mode for previewing changes without applying
- Colorful, user-friendly terminal output using [Rich](https://github.com/Textualize/rich)
- Easy to extend and integrate into your workflow


## Installation

```bash
pip install yark
````

Or install from source for development:

```bash
git clone https://github.com/yourusername/yark.git
cd yark
pip install -e .
```


## Usage

Yark provides a command line interface with three main commands:

### Create a new structure

Creates directories and files as specified in your YAML config.

```bash
yark create --path ./myproject
```

Preview changes without applying:

```bash
yark create --path ./myproject --dry-run
```

### Update an existing structure

Adds or removes directories/files to match the YAML config.

```bash
yark update --path ./myproject
```

### List current directory structure

Shows the current structure in a tree-like format.

```bash
yark list --path ./myproject
```

---

## YAML Structure Example

Define your directory and file layout using a YAML file like:

```yaml
project/:
  - src/:
      - module/:
        - __init__.py
        - utils.py
      - tests/: []
  - README.md
  - pyproject.toml
```

* Folders end with `/`
* Files are listed as strings inside folder lists
* Empty folders use empty lists (`tests/: []`)


## Development

Want to contribute or customize Yark?

1. Clone the repo

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run tests:

```bash
pytest
```

4. Use editable install for iterative development:

```bash
pip install -e .
```

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## Acknowledgments

* [Rich](https://github.com/Textualize/rich) for beautiful terminal output
* Inspired by the simplicity and flexibility of YAML for project scaffolding

---

*Start structuring your projects with Yark and never worry about tedious folder setup again!*

