# AI assistance log

Rajat gave ChatGPT the assignment in one message. The three quoted requests
below come from that message. Each entry records the resulting code or
documentation, the implementation decision made during the assisted work, and
the check that was run. The checks were run by ChatGPT in a fresh virtual
environment using CPython 3.12.14.

| Request given to ChatGPT | What ChatGPT produced | What was changed or ruled out and why | How it was verified |
| --- | --- | --- | --- |
| “Create a small, reproducible Python project (a command-line text-statistics tool: word count, top words, average word length) and document how an AI coding assistant helped you.” | A statistics module, a CLI, and a sample input file. | Used alphabetical ordering for words with equal counts so the result has a documented tie rule. Counted average length before case folding because folding can expand characters. | The normal-input, tie-order, and Unicode tests passed. The sample command printed six words and an average length of 4.17. |
| “The working tool, with a command-line interface (argparse or similar), input validation and clear error messages for a missing or empty file.” | Argument parsing and file validation in `main.py`. | Treated whitespace-only input as empty and rejected unreadable encodings instead of dropping bytes, which could silently change the counts. | CLI tests verified missing, empty, whitespace-only, and invalid UTF-8 input. They checked both the error message and exit code 2. |
| “At least 5 tests with pytest (or assert-based) covering normal, empty and invalid input.” | Nine assertion-based tests using Python's built-in `unittest`. | Selected `unittest` to keep setup offline and included subprocess tests to check the CLI itself. | All nine tests passed with `python -m unittest discover -s tests -v` in the fresh environment. |

## Responsible use

I would never paste passwords, API keys, access tokens, customer records,
or private company documents into an AI assistant. I would reproduce issues
with synthetic or redacted examples. I review generated code for how it handles
inputs, files, dependencies, and errors, then run the tests and compare the
output with a small example I can check by hand.
