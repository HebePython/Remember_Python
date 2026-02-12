# Python Project Boilerplate

A professional Python project structure demonstrating best practices for medium-level applications.

## 🎯 Project Suggestions

This boilerplate can be adapted for various projects:

1. **Task Management API** - REST API with database integration
2. **CLI File Organizer** - Automatically organize files by rules
3. **Web Scraper & Data Pipeline** - Scrape, clean, and analyze data
4. **Chat Application** - Real-time communication with WebSockets
5. **Personal Finance Tracker** - Track expenses and generate reports

## 📁 Project Structure

```
.
├── src/myapp/              # Main application package
│   ├── __init__.py         # Package initialization
│   ├── models.py           # Domain models (Task, TaskManager)
│   ├── utils.py            # Utility functions
│   └── main.py             # Application entry point
├── tests/                  # Test package
│   ├── __init__.py
│   ├── conftest.py         # Pytest fixtures and configuration
│   ├── test_models.py      # Unit tests for models
│   ├── test_utils.py       # Unit tests for utils
│   └── test_integration.py # Integration tests
├── pyproject.toml          # Project metadata and configuration
├── requirements.txt        # Production dependencies
├── requirements-dev.txt    # Development dependencies
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## 🚀 Setup Instructions

### 1. Create a Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate
```

### 2. Install Dependencies

```bash
# Install development dependencies (includes pytest, coverage, etc.)
pip install -r requirements-dev.txt

# Or install the package in editable mode with dev dependencies
pip install -e ".[dev]"
```

### 3. Run the Application

```bash
# Run the example application
python -m myapp.main

# Or directly
python src/myapp/main.py
```

## 🧪 Testing with Pytest

### Basic Test Commands

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_models.py

# Run specific test class
pytest tests/test_models.py::TestTask

# Run specific test function
pytest tests/test_models.py::TestTask::test_task_creation
```

### Parallel Testing (Speed Up Tests!)

```bash
# Run tests in parallel using all CPU cores
pytest -n auto

# Run tests on 4 cores
pytest -n 4

# Combine with other options
pytest -n auto -v
```

The `-n` flag uses `pytest-xdist` to distribute tests across multiple CPU cores, significantly speeding up test execution!

### Test Coverage

```bash
# Run tests with coverage report
pytest --cov=src/myapp

# Generate HTML coverage report
pytest --cov=src/myapp --cov-report=html

# Open the report (generates in htmlcov/)
open htmlcov/index.html
```

### Test Markers

```bash
# Run only unit tests
pytest -m unit

# Skip slow tests
pytest -m "not slow"

# Run only integration tests
pytest -m integration
```

### Useful Pytest Options

```bash
# Stop after first failure
pytest -x

# Show local variables in tracebacks
pytest -l

# Run tests that failed last time
pytest --lf

# Run last failed first, then others
pytest --ff

# Show print statements
pytest -s

# Detailed output for failures
pytest -vv
```

## 📊 Code Quality

### Format Code (Black)

```bash
# Format all Python files
black src/ tests/

# Check without modifying
black --check src/ tests/
```

### Lint Code (Ruff)

```bash
# Run linter
ruff check src/ tests/

# Auto-fix issues
ruff check --fix src/ tests/
```

## 🎓 What You'll Learn

### 1. **Project Structure**
- Proper package organization with `src/` layout
- Separation of concerns (models, utils, main logic)
- Test organization matching source structure

### 2. **OOP Principles**
- Classes and dataclasses (`Task`, `TaskManager`)
- Encapsulation and data hiding
- Enums for type safety
- Inheritance (can be extended)

### 3. **Testing Best Practices**
- Writing unit tests and integration tests
- Using fixtures for reusable test components
- Parametrized tests for multiple scenarios
- Mocking and test isolation
- Parallel test execution for speed
- Code coverage measurement

### 4. **Python Features**
- Type hints for better code quality
- Dataclasses for cleaner models
- Context managers (`with` statements)
- List comprehensions and generators
- Property decorators

### 5. **Development Tools**
- pytest for testing
- Black for code formatting
- Ruff for linting
- Coverage.py for test coverage
- Virtual environments for dependency isolation

## 🔧 Key Concepts Demonstrated

### Fixtures (conftest.py)
Reusable test components that provide data or setup:

```python
@pytest.fixture
def sample_task():
    return Task(title="Sample", priority=Priority.MEDIUM)

def test_something(sample_task):
    # sample_task is automatically provided
    assert sample_task.title == "Sample"
```

### Parametrized Tests
Run the same test with different inputs:

```python
@pytest.mark.parametrize("input,expected", [
    ("test", True),
    ("", False),
])
def test_validation(input, expected):
    assert validate(input) == expected
```

### Test Markers
Categorize and selectively run tests:

```python
@pytest.mark.slow
def test_performance():
    # Long-running test
    pass

@pytest.mark.integration
def test_full_workflow():
    # Test multiple components together
    pass
```

## 📝 Next Steps

1. **Choose a project** from the suggestions above
2. **Modify the models** in `models.py` to fit your domain
3. **Add your business logic** in new modules
4. **Write tests first** (TDD approach) or alongside your code
5. **Run tests frequently** with `pytest -n auto` for fast feedback
6. **Check coverage** to ensure thorough testing
7. **Keep code clean** with Black and Ruff

## 🛠️ Extending the Boilerplate

### Add a Database (SQLite/PostgreSQL)
```bash
pip install sqlalchemy
```

### Add a Web Framework (FastAPI)
```bash
pip install fastapi uvicorn
```

### Add a CLI (Click)
```bash
pip install click
```

### Add Web Scraping (BeautifulSoup)
```bash
pip install beautifulsoup4 requests
```

## 📚 Resources

- [Pytest Documentation](https://docs.pytest.org/)
- [Python Packaging User Guide](https://packaging.python.org/)
- [Real Python - Testing](https://realpython.com/pytest-python-testing/)
- [Effective Python Testing With Pytest](https://realpython.com/pytest-python-testing/)

## 💡 Tips

1. **Write tests as you code** - Don't wait until the end
2. **Keep tests fast** - Use parallel testing (`-n auto`)
3. **Use fixtures** - Avoid code duplication in tests
4. **Test edge cases** - Not just the happy path
5. **Aim for >80% coverage** - But 100% is not always necessary
6. **Run tests before committing** - Catch issues early

---

Happy coding! 🎉
