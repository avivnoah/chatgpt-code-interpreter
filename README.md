# ChatGPT Code Interpreter

This project demonstrates a Python agent that can execute code and answer questions using LangChain, OpenAI, and experimental agent toolkits. It also includes a CSV agent for data analysis.

## Features
- Generates QR codes for a given URL using Python code execution.
- Answers questions about CSV files using an LLM-powered agent.
- Uses environment variables for API keys and configuration.
- Pipenv for dependency management and virtual environment.

## Files
- `main.py`: Main script for running the agents.
- `episode_info.csv`: Example CSV file for agent queries.
- `.env`: Store your environment variables (e.g., OpenAI API key).
- `Pipfile`: Pipenv dependency manifest.
- `.gitignore`: Git ignore rules (see below).

## Setup
1. Install [Pipenv](https://pipenv.pypa.io/en/latest/):
   ```bash
   pip install pipenv
   ```
2. Install dependencies:
   ```bash
   pipenv install
   ```
3. Activate the virtual environment:
   ```bash
   pipenv shell
   ```
4. Add your OpenAI API key to `.env`:
   ```
   OPENAI_API_KEY=your-key-here
   ```
5. Run the main script:
   ```bash
   python main.py
   ```

## Usage
- The agent will generate 15 QR codes in a `qrcodes/` folder.
- The CSV agent will answer questions about `episode_info.csv`.

## Requirements
- Python 3.12+
- Pipenv
- OpenAI API key

## License
MIT
