# PyConvert: A Markdown to HTML Converter

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![Pytest](https://img.shields.io/badge/Testing-Pytest-0A9EDC?logo=pytest&logoColor=white)](https://docs.pytest.org/en/latest/)
[![GitHub](https://img.shields.io/badge/GitHub-Repo-brightgreen?style=flat&logo=github)](https://github.com/m-arifin-ilham/pyconvert)

---

## Overview

This project is **PyConvert**, a simple command-line utility built with Python that converts Markdown files to HTML. It is a practical tool designed for developers who need to quickly transform Markdown documents into web-ready HTML without using a large text editor or web service.

The purpose of this project is to showcase core programming skills, including:
* Building a **command-line interface (CLI)**.
* Implementing robust **file I/O operations** and **error handling**.
* Leveraging external libraries (`markdown`) to solve a specific problem.

## Features

* 📝 **Markdown to HTML Conversion:** Converts the content of a Markdown file to its corresponding HTML.
* 💻 **Command-Line Interface:** Allows users to specify input and output file paths directly from the terminal.
* 🛡️ **Robust Error Handling:** Gracefully handles scenarios where the input file does not exist.
* 🧪 **Test-Driven Development (TDD):** The tool was developed with a TDD approach, ensuring the core functionality is reliable and well-tested.

## Technologies Used

* **Python:** Core programming language.
* **argparse:** A built-in Python library for parsing command-line arguments.
* **markdown:** An external library for converting Markdown to HTML.
* **Pytest:** The testing framework used to drive development.

---

## Getting Started

Follow these instructions to set up and run the project locally.

### Prerequisites

* Python 3.8+ installed on your system.

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/m-arifin-ilham/pyconvert
    cd pyconvert
    ```

2.  **Set up a Python virtual environment:**
    ```bash
    python -m venv venv
    # On Windows:
    .\venv\Scripts\activate
    # On macOS/Linux:
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

### How to Run the Tool

To convert a Markdown file to HTML, run the `app.py` script and provide the paths for the input and output files.

```bash
# Example:
python app.py input.md output.html
```

### How to Run Tests

A comprehensive test suite is included to validate the core conversion logic.

1.  Ensure your virtual environment is active.

2.  Run the tests:
    ```bash
    python -m pytest
    ```

---

## Future Enhancements

* **Error Handling for File Types:** Add support for checking if the input file has a .md extension.

* **Multiple Output Formats:** Extend the tool to support converting to other formats like plain text or PDF.

* **Improved CLI:** Add more advanced command-line options, such as a --help flag or a --verbose flag for more detailed output.

---

*Developed by [Muhammad Arifin Ilham](https://www.linkedin.com/in/arifin-ilham-at-ska/)*
*Current Date: September 1, 2025*