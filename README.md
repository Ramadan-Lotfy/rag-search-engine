# RAG Search Engine

A command-line movie search engine built with Python as part of the Webflyx RAG learning project.

## Features

- Search movies by title using keywords.
- Case-insensitive search.
- Partial title matching.
- Display up to five matching movies.
- Load movie data from a local JSON dataset.

## Tech Stack

- Python
- uv
- argparse
- JSON

## Project Structure

```text
rag-search-engine/
├── cli/
│   ├── keyword_search_cli.py
│   └── lib/
│       ├── keyword_search.py
│       └── search_utils.py
├── data/
│   └── movies.json
├── .gitignore
├── .python-version
├── pyproject.toml
└── uv.lock
```

## Requirements

- Python
- [uv](https://docs.astral.sh/uv/)

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Ramadan-Lotfy/rag-search-engine.git
cd rag-search-engine
```

### 2. Create a virtual environment

```bash
uv venv
source .venv/bin/activate
```

### 3. Prepare the dataset

Download the movie dataset and save it as `data/movies.json`.

Dataset:
[Webflyx Movie Dataset](https://storage.googleapis.com/qvault-webapp-dynamic-assets/course_assets/course-rag-movies.json)

Create the directory if necessary:

```bash
mkdir -p data
```

### 4. Run the CLI

Search for movies by title:

```bash
uv run cli/keyword_search_cli.py search "The Matrix"
```

Example output:

```text
Searching for: The Matrix
1. The Matrix
```

## Current Implementation

The search implementation uses case-insensitive substring matching and returns a maximum of five matching movies, preserving the dataset's original ID order.

## Learning Objectives

- Python command-line interfaces with `argparse`.
- JSON dataset loading.
- String manipulation and keyword matching.
- Python project organization.
- Git version control and development workflow.

## License

This project is developed for educational purposes as part of the Boot.dev learning curriculum.