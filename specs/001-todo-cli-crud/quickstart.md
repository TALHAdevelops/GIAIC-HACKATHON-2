# Quickstart for Todo Console App

This guide explains how to run the Todo Console App.

## Prerequisites
- Python 3.13 or newer.
- `uv` package manager installed.

## Setup
1.  **Clone the repository** (if applicable).
2.  **Create a virtual environment** using `uv`:
    ```bash
    uv venv
    ```
3.  **Activate the virtual environment**:
    - On Windows:
      ```bash
      .venv\Scripts\activate
      ```
    - On macOS/Linux:
      ```bash
      source .venv/bin/activate
      ```
4.  **Install dependencies** (if any are added in the future):
    ```bash
    uv pip install -r requirements.txt
    ```
    *(Note: Currently, there are no external dependencies)*

## Running the Application
To start the application, run the `main.py` script from the `src` directory:

```bash
python src/main.py
```

The application will start, and you will see the main menu, from which you can manage your tasks.
