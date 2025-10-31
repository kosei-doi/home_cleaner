# Contributing to Home Cleaner

Thank you for your interest in contributing to Home Cleaner! This document provides guidelines for contributing.

## Getting Started

### Prerequisites

- Python 3.10 or higher
- pip
- git

### Development Setup

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/yourusername/home-cleaner.git
   cd home-cleaner
   ```

3. Install the project in development mode:
   ```bash
   pip install -e .[dev]
   ```

4. Verify the installation:
   ```bash
   home-cleaner --version
   ```

## Code Style

### Python Style Guide

- Follow [PEP 8](https://pep8.org/) conventions
- Use type hints where appropriate
- Keep functions focused and small
- Use descriptive variable names

### Formatting

We use `black` for code formatting and `ruff` for linting:

```bash
# Format code
black src tests

# Check linting
ruff check src tests

# Auto-fix linting issues
ruff check --fix src tests
```

## Branching Strategy

- **main**: Stable, production-ready code
- **develop**: Development branch for new features
- **feature/**: Feature branches (e.g., `feature/add-notifications`)
- **fix/**: Bug fix branches (e.g., `fix/task-deletion-bug`)
- **docs/**: Documentation updates

### Creating a Branch

```bash
# Create and switch to a new feature branch
git checkout -b feature/your-feature-name

# Or from develop
git checkout develop
git pull origin develop
git checkout -b feature/your-feature-name
```

## Making Changes

### Workflow

1. Create a new branch for your changes
2. Make your changes
3. Write or update tests
4. Run tests and linting:
   ```bash
   pytest
   black src tests
   ruff check src tests
   ```
5. Commit your changes (see commit message guidelines below)
6. Push to your fork
7. Open a Pull Request

### Commit Messages

Use clear, descriptive commit messages:

- Use the imperative mood ("Add feature" not "Added feature")
- Start with a capital letter
- Keep the first line under 72 characters
- Reference issues/PRs if applicable

Examples:
```
Add task filtering by room
Fix task completion bug
Update README with usage examples
```

## Testing

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=home_cleaner --cov-report=html
```

### Writing Tests

- Place tests in the `tests/` directory
- Use descriptive test function names: `test_function_name_scenario`
- Test both success and error cases
- Keep tests focused and independent

## Pull Request Process

1. Ensure all tests pass
2. Ensure code is formatted and linted
3. Update documentation if needed
4. Add a clear description of your changes
5. Reference any related issues
6. Request review from maintainers

### PR Checklist

- [ ] Code follows the style guidelines
- [ ] Tests added/updated and passing
- [ ] Documentation updated
- [ ] Commit messages are clear
- [ ] No merge conflicts

## Reporting Issues

When reporting issues, please include:

- Description of the problem
- Steps to reproduce
- Expected behavior
- Actual behavior
- Python version
- OS version
- Any relevant error messages

## Questions?

Feel free to open an issue for questions or discussion.

Thank you for contributing to Home Cleaner!
