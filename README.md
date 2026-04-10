# Legal Log Summarizer

A Python script that reads a CSV of legal log entries, filters for high-priority UK records, and uses the Claude AI API to summarize them into a clear JSON format.

---

## What it does

1. **Loads** `legal_logs.csv` and filters for records where `priority == "High"` and `region == "UK"`
2. **Builds** a structured prompt using XML tags around each log entry
3. **Sends** the prompt to Claude Haiku and prints a JSON-formatted summary

---

## Prerequisites

Before you start, make sure you have the following installed on your computer:

- **Python 3.8 or higher** — [Download Python](https://www.python.org/downloads/)
- **pip** — Python's package manager, included with most Python installations
- **An Anthropic API key** — [Get one here](https://console.anthropic.com/settings/api-keys)

To check if Python is installed, open your terminal and run:

```bash
python --version
```

---

## Installation

### 1. Clone or download this repository

If you have Git installed:

```bash
git clone <your-repo-url>
cd <repo-folder>
```

Or download the ZIP from GitHub, unzip it, and open that folder in your terminal.

### 2. Install dependencies

Run the following command in the project folder:

```bash
pip install pandas anthropic python-dotenv
```

This installs:
- `pandas` — for reading and filtering the CSV file
- `anthropic` — the official Python SDK for the Claude API
- `python-dotenv` — for securely loading your API key from a `.env` file

---

## Configuration

### 3. Add your API key

The project includes a file called `.env` where you store your API key. This file is **never uploaded to GitHub**, keeping your key private.

Open `.env` in any text editor and replace the placeholder with your actual key:

```
ANTHROPIC_API_KEY=your-api-key-here
```

For example:

```
ANTHROPIC_API_KEY=sk-ant-api03-...
```

Save the file. Do not share this file or commit it to version control.

---

## Adding your data

### 4. Prepare your CSV file

The script reads from a file called `legal_logs.csv` in the same folder. It must have these columns:

| Column     | Description                                      |
|------------|--------------------------------------------------|
| `id`       | A unique identifier for each log entry           |
| `priority` | Priority level — the script filters for `High`   |
| `region`   | Region code — the script filters for `UK`        |
| `body`     | The text content of the log entry                |

A sample row:

```
id,priority,region,body
101,High,UK,Unauthorized access attempt detected on the GDPR sensitive data server.
```

Make sure your file is named exactly `legal_logs.csv` and is saved in the same folder as `bridge_script.py`.

---

## Running the script

### 5. Run it

In your terminal, from the project folder, run:

```bash
python bridge_script.py
```

### 6. Read the output

If everything is set up correctly, you will see something like:

```
--- CLAUDE 4.5 HAIKU SUMMARY ---
{
  "logs": [
    {
      "id": 101,
      "summary": "Unauthorized external access attempt on GDPR-sensitive server."
    }
  ]
}
```

---

## Troubleshooting

**`ModuleNotFoundError`** — You haven't installed the dependencies yet. Run `pip install pandas anthropic python-dotenv`.

**`API Connection Error`** — Your API key may be missing or incorrect. Double-check your `.env` file.

**Empty output / no records found** — Your CSV may not have any rows where `priority` is `High` and `region` is `UK`. Check your data and column names match exactly.

**`python: command not found`** — Try `python3` instead of `python`.
