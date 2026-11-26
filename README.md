# Text Statistics CLI

Read a UTF-8 text file and report its word count, most frequent words, and
average word length. Copy the project folder to a clean computer and run the
commands below from inside `text_stats_project`.

## Setup

The tested interpreter is CPython 3.12.14, pinned in `.python-version`.
Install Python 3.12 before starting. The project has zero third-party packages.

On Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, open Command Prompt in the project folder
and run `.venv\Scripts\activate.bat`.

On macOS or Linux:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Then, on either platform:

```text
python -m pip install --no-index -r requirements.txt
python env_check.py
python main.py sample.txt --top 3
python -m unittest discover -s tests -v
```

## Sample output

```text
Word count: 6
Average word length: 4.17
Top words:
  is: 2
  python: 2
  fun: 1
```

Use `python main.py --help` for CLI options. Quote a path that contains spaces.
`--top` defaults to five and takes a positive integer. Words are consecutive
letters for ordinary English input. Punctuation such as apostrophes and
hyphens splits words, and digits are ignored. Frequency counts ignore case,
ties are sorted alphabetically, and average length uses the original words.
Input errors are printed to standard error and return exit code 2.

See [AI_ASSIST_LOG.md](AI_ASSIST_LOG.md) for the assistance record and
responsible-use note.
