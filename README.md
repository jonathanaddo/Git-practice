# Git Practice

A repository used to practise Git, GitHub, Python programming, and software development workflows.

## Features

- Git version control practice
- Branching and merging
- Merge conflict resolution
- GitHub Pull Requests
- GitHub Actions and automated testing
- Python programming and unit testing

## Project Structure

```text
Git-Practice/
│
├── main.py
├── test_main.py
├── sensor.py
├── .gitignore
├── README.md
└── .github/
    └── workflows/
        └── python-tests.yml
```

##  Requirements

- Python 3.13 or later
- Git

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/jonathanaddo/Git-practice.git
   ```

2. Navigate into the project directory:

   ```bash
   cd Git-Practice
   ```

3. Run the main program:

   ```bash
   python main.py
   ```

4. Run the automated tests:

   ```bash
   python -m unittest -v
   ```

## Testing

This project uses Python's built-in `unittest` framework to test its power calculation functions.

The automated tests verify:

- Electrical power calculations.
- Mechanical output power calculations.

Tests can be executed locally using:

```bash
python -m unittest -v
```

## Contributing

Contributions and suggestions are welcome.

To contribute:

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Submit a Pull Request for review.