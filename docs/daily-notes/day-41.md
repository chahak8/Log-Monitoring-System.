# Day 41: Project Finalisation & Code Cleanup

## 1. What is Project Finalisation?

Project finalisation is the process of preparing a software application so that it is organised, understandable, testable, maintainable, and ready to be shared with others.

It involves:
- Code cleanup
- Dependency management
- Testing
- Documentation preparation
- Version control
- Project structure verification

## 2. What is Maintainability?

Maintainability refers to how easily software can be understood, modified, debugged, and improved.

Good practices:
- Use meaningful variable and function names.
- Avoid unnecessary duplicate code.
- Remove unused imports.
- Organise files properly.
- Add comments wherever necessary.

## 3. What are Dependencies?

Dependencies are external libraries or packages required by an application to function.

Examples used in our project:
- FastAPI
- Uvicorn
- Pydantic
- Pytest
- HTTPX

## 4. What is requirements.txt?

`requirements.txt` is a file that lists the Python packages required by a project.

It helps other developers install the necessary dependencies.

To generate it:

```bash
pip freeze > requirements.txt
```

To install dependencies:

```bash
pip install -r requirements.txt
```

### Understanding pip freeze

- `pip`: Python package installer.
- `freeze`: Displays installed packages and their versions.
- `>`: Redirects output into a file.
- `requirements.txt`: Destination file.

Note: Review the generated file because `pip freeze` can include packages that aren't actually required by the project.

## 5. What is .gitignore?

`.gitignore` is a file that tells Git which files and folders should be excluded from version control.

Examples:

```gitignore
venv/
.venv/
__pycache__/
*.py[cod]
.pytest_cache/
.env
logs/application.log
.vscode/
```

Important:
- Virtual environments should generally not be uploaded.
- Passwords and API keys should never be committed.
- Generated cache files are unnecessary in Git.
- Sample project data should be preserved when needed.

A `.gitignore` file does not automatically untrack files that Git is already tracking.

## 6. What is Git?

Git is a distributed version control system used to track changes in source code.

It allows developers to:
- Track modifications.
- Maintain project history.
- Create branches.
- Collaborate with other developers.
- Restore earlier versions.

## 7. Git vs GitHub

| Git | GitHub |
|---|---|
| Version control system | Online platform for hosting Git repositories |
| Installed locally | Cloud-based service |
| Tracks code changes | Helps share and collaborate on code |
| Works without internet | Usually requires internet for remote collaboration |

## 8. Important Git Commands

Initialise a repository:

```bash
git init
```

Check repository status:

```bash
git status
```

Add files to staging:

```bash
git add .
```

Commit changes:

```bash
git commit -m "Initial project commit"
```

Rename the current branch:

```bash
git branch -m main
```

### Git Workflow

Working Directory → Staging Area → Local Repository

- Working Directory: Where files are created and modified.
- Staging Area: Files selected for the next commit.
- Local Repository: Stores committed project history.

## 9. What is a Virtual Environment?

A virtual environment is an