# Home Cleaner

A command-line tool for managing and organizing your home cleaning tasks.

## Features

- **Task Management**: Add, list, complete, and delete cleaning tasks
- **Room Organization**: Assign tasks to specific rooms (kitchen, bathroom, etc.)
- **Due Dates**: Track when tasks need to be completed
- **Notes**: Add additional context to tasks
- **Completion Tracking**: Mark tasks as completed and filter by status

## Installation

### Prerequisites

- Python 3.10 or higher
- pip (Python package installer)

### Install from Source

```bash
# Clone the repository
git clone <your-repo-url>
cd home-cleaner

# Install in development mode
pip install -e .[dev]
```

## Usage

### Add a Task

```bash
home-cleaner add "Mop kitchen floor" --room kitchen --due 2025-11-05
```

### List Tasks

```bash
# List all tasks (including completed)
home-cleaner list

# List only pending tasks
home-cleaner list --pending
```

### Complete a Task

```bash
home-cleaner complete 1
```

### Delete a Task

```bash
home-cleaner remove 1
```

### Get Help

```bash
home-cleaner --help
home-cleaner add --help
```

## Data Storage

Tasks are stored in a SQLite database located at:
- Linux/macOS: `~/.local/share/home_cleaner/home_cleaner.db`
- Windows: `%LOCALAPPDATA%\home_cleaner\home_cleaner.db`

## Development

### Setup Development Environment

```bash
# Clone the repository
git clone <your-repo-url>
cd home-cleaner

# Install dependencies
pip install -e .[dev]
```

### Run Tests

```bash
pytest
```

### Code Formatting

```bash
# Format with black
black src tests

# Lint with ruff
ruff check src tests
```

## Roadmap

- [ ] Task filtering and search
- [ ] Recurring tasks (daily, weekly, monthly)
- [ ] Task priorities
- [ ] Export tasks to CSV/JSON
- [ ] Calendar integration
- [ ] Reminder notifications
- [ ] Multi-user support
- [ ] Web UI

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on how to contribute.

## License

MIT License - see [LICENSE](LICENSE) for details.

