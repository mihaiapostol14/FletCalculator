<div align="center">

# NOVA Calculator

**A polished, keyboard-friendly desktop calculator built with Python and Flet.**

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-not%20specified-lightgrey)](https://github.com/mihaiapostol14/FletCalculator)
[![Build](https://img.shields.io/badge/build-not%20configured-lightgrey)](https://github.com/mihaiapostol14/FletCalculator/actions)
[![GitHub Stars](https://img.shields.io/github/stars/mihaiapostol14/FletCalculator?style=flat&logo=github)](https://github.com/mihaiapostol14/FletCalculator/stargazers)

[Preview](#preview) · [Features](#features) · [Installation](#installation) · [Usage](#usage) · [Code notes](#code-notes)

</div>

## Preview

<div align="center">

![NOVA Calculator application preview](https://github.com/mihaiapostol14/FletCalculator/blob/4415fb86241d5526f3fcec586ba74cc210ca00dc/assets/preview.png)

</div>

## Overview

NOVA Calculator is a compact desktop calculator with a dark interface, a high-contrast display, and both on-screen and keyboard controls. It supports the four basic arithmetic operations and percentage conversion, with simple handling for incomplete or invalid expressions.

## Features

- ➕➖✖️➗ Perform addition, subtraction, multiplication, and division.
- ⌨️ Enter numbers and operators using the calculator buttons or keyboard/numpad.
- 💯 Convert the current final operand to a percentage.
- 🧹 Clear the current expression or remove the last character.
- 🎨 Use a responsive dark-themed interface with a clear, right-aligned display.
- ⚠️ Display an error state when an expression cannot be evaluated.

## Architecture

This is a **single-process Python desktop GUI**, implemented in `calculator.py` with [Flet](https://flet.dev/). Flet provides the page, controls, event handling, and desktop app integration. Arithmetic is performed in the client application; there is no Django or FastAPI service, database, or network API in the calculator's application flow. The repository's `requirements.txt` pins the Python packages used by the project.

## Installation

### Prerequisites

- Python 3.8 or higher ([download Python](https://www.python.org/downloads/))
- Git ([download Git](https://git-scm.com/))
- `pip` (included with most Python installations)
- `venv` (included with Python) or an alternative virtual-environment manager

### Clone the repository

```bash
git clone https://github.com/mihaiapostol14/FletCalculator.git
cd FletCalculator
```

### Create and activate a virtual environment

Create the environment:

```bash
python -m venv .venv
```

Activate it in your shell:

```bash
# Linux / macOS
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1

# Windows Command Prompt
.venv\Scripts\activate.bat
```

### Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Usage

Start the calculator from the repository root:

```bash
python calculator.py
```

Use the displayed buttons or your keyboard. `Enter` evaluates the expression, `Backspace` removes the last character, and `Escape` or `Delete` clears it.

## Project structure

```text
FletCalculator/
├── assets/
│   ├── icon/
│   │   └── calculator.ico
│   └── preview.png
├── calculator.py          # Flet UI, input handling, and calculator logic
├── requirements.txt       # Pinned Python dependencies
└── README.md
```

## Code notes

A brief review of the current implementation identified a security-sensitive calculation path: `calculate()` evaluates the expression with Python's built-in `eval()`. The current UI constructs expressions from calculator buttons and keyboard events, and the display is read-only, which limits ordinary input; nevertheless, `eval()` is unsafe as a general expression evaluator. Before adding text entry, remote input, or other ways to supply expressions, replace it with a restricted parser (or a tightly validated arithmetic grammar) rather than evaluating arbitrary Python expressions.

Other maintenance observations:

- `math` is imported but unused; remove it or use it for an explicit feature.
- The broad `except Exception` in `calculate()` hides the distinction between malformed input and arithmetic errors. Catch expected exceptions (for example, `SyntaxError`, `ValueError`, and `ZeroDivisionError`) and provide intentional user feedback.
- The application logic and UI are currently combined in one class/file. Separating expression handling from Flet controls would make the calculator easier to test.
- The code is generally readable, but adding consistent type annotations and running a formatter/linter such as Ruff would improve maintainability and PEP 8 consistency.

The build badge currently indicates that no CI build workflow is configured. No license is declared in the repository; the license badge reflects that status. Add a license file and a CI workflow if you want to publish those claims as project metadata.

## Author

[Mihai Apostol](https://github.com/mihaiapostol14)
