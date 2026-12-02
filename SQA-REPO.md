# Software Quality Assurance Project Report

## Project Information

- Course: COMP 5710 - Software Quality Assurance
- Semester: Fall 2026
- University: Auburn University
- Team Name: SOLO
- Team Member: Holland Castor
- Repository: hec0059/SOLO-FALL2026-SQA

## 1. Assignment Completion

| Task | Status |
|---|---|
| Extract the supplied slikube.zip project | Completed |
| Enter team information in the provided spreadsheet | Access requested; awaiting permission |
| Create a public GitHub repository | Completed |
| Create README.md with team information | Completed |
| Automatically fuzz 10 Python methods | Completed |
| Automatically execute fuzzing through GitHub Actions | Completed |
| Integrate software forensics into 10 Python methods | Completed |
| Implement continuous integration | Completed |
| Provide execution logs and screenshots | Completed |
| Create SQA-REPO.md | Completed |

Note: I wasn't sure if I needed to fill out the spreadsheet since I was working solo.

## 2. Automated Fuzz Testing

Automated fuzz testing was implemented in fuzz.py using
Python's random module with a fixed random seed of 5710
to support reproducibility.

The fuzzer generates normal, unexpected, empty, and
malformed inputs and records exceptions without stopping
the remaining tests.

The following 10 methods were fuzzed:

| File | Method | Inputs | Exceptions |
|---|---|---:|---:|
| scanner.py | isValidUserName | 113 | 0 |
| scanner.py | isValidPasswordName | 113 | 0 |
| scanner.py | isValidKey | 113 | 0 |
| scanner.py | checkIfValidSecret | 113 | 0 |
| scanner.py | checkIfValidKeyValue | 113 | 0 |
| scanner.py | scanUserName | 103 | 0 |
| scanner.py | scanPasswords | 103 | 0 |
| scanner.py | scanKeys | 103 | 0 |
| parser.py | getSingleDict4MultiDocs | 105 | 2 |
| scanner.py | runScanner | 100 | 100 |
| **Total** | **10 methods** | **1079** | **102** |

### Fuzz Testing Results

- Total inputs tested: 1079
- Inputs completed without exceptions: 977
- Total exceptions: 102
- Distinct exception types: 3

Completion without an exception does not necessarily
establish functional correctness.

### Bugs Discovered

#### Bug 1: IndexError

- File: parser.py
- Method: getSingleDict4MultiDocs
- Reproducing input: [[]]
- Occurrences: 1
- Cause: The method attempts to access the first element
  of an empty nested list.
- Suggested correction: Check that the list is nonempty
  before accessing its first element.

#### Bug 2: TypeError

- File: parser.py
- Method: getSingleDict4MultiDocs
- Reproducing input: [{1: 'a'}, {1: 'b'}]
- Occurrences: 1
- Cause: Duplicate integer keys trigger an operation
  that attempts to concatenate an integer with a string.
- Suggested correction: Validate or normalize key types
  before generating replacement keys.

#### Bug 3: UnboundLocalError

- File: scanner.py
- Method: runScanner
- Occurrences: 100
- Reproducing input: A directory containing no YAML
  manifests.
- Cause: sarif_json is assigned while processing YAML
  manifests but is returned even when no manifests
  are processed.
- Suggested correction: Initialize sarif_json before
  processing manifests and handle empty directories.

The discovered defects were documented rather than
repaired because the assignment focuses on implementing
software quality assurance activities and reporting bugs.

### Fuzzing Evidence

- fuzz.py
- logs/fuzz-results.txt
- logs/github-actions/ci-fuzz-results.txt
- screenshots/fuzzing-results.png

## 3. Software Forensics

Software forensics was implemented in forensics.py using
Python's logging module and a reusable function decorator.

The @forensic_event decorator was integrated into the
same 10 existing methods listed in the fuzzing section.

Nine methods were modified in scanner.py and one method
was modified in parser.py.

The forensic logs record:

- UTC timestamps
- Component and method names
- Unique call identifiers
- Execution start status
- Successful execution status
- Failure status
- Exception types
- Return types
- Execution duration in milliseconds

Sensitive input values are not recorded by the forensic
logging module. Exceptions are logged and raised again
to preserve the original behavior of the methods.

### Forensics Results

The local forensic execution produced:

- 10 distinct instrumented methods
- 2918 recorded function calls
- 5836 forensic log entries

The number of recorded calls exceeded the number of
direct fuzzing inputs because instrumented methods also
called other instrumented methods.

The fuzzing results remained unchanged after integrating
forensics, with 1079 inputs and 102 exceptions.

### Forensics Evidence

- forensics.py
- scanner.py
- parser.py
- logs/forensics-results.txt
- logs/forensics-execution.txt
- logs/github-actions/forensics-results.txt
- screenshots/forensics-results.png

## 4. Regression Testing

The original project was tested before implementing
the software quality assurance modifications.

The baseline test suite contained 175 tests:

- 101 tests passed.
- 74 tests encountered errors.

The baseline errors included missing files referenced
through original developer-specific paths, uninitialized
variables, inconsistent return values, and a missing
dictionary key.

The 101 originally passing tests were selected as a
regression suite and recorded in ci-tests.txt.

All 101 regression tests continued to pass after
implementing fuzzing and software forensics.

The complete original baseline log was preserved.
The 74 original errors were not represented as passing
tests or silently removed from the project.

### Regression Testing Evidence

- ci-tests.txt
- logs/baseline-tests.txt
- logs/regression-tests.txt
- logs/github-actions/ci-tests.txt

## 5. Continuous Integration

Continuous integration was implemented using GitHub
Actions in:

.github/workflows/python.build.yml

The workflow is configured to execute automatically
on pushes and pull requests and can also be triggered
manually.

The workflow performs the following activities:

1. Checks out the repository.
2. Configures Python 3.12.
3. Installs the required Python dependencies.
4. Installs yq.
5. Compiles and imports the Python modules.
6. Executes the 101 regression tests.
7. Automatically executes fuzz.py.
8. Verifies the fuzzing results.
9. Verifies forensic logging for all 10 methods.
10. Uploads execution logs as workflow artifacts.

### Continuous Integration Results

- Workflow: Software Quality Assurance CI
- Run ID: 46799086472
- Trigger: Git push
- Branch: main
- Initial commit: df8bf2c
- Job: sqa
- Job execution duration: 26 seconds
- Overall workflow duration: 31 seconds
- Final status: Success
- Regression tests: 101 passed
- Fuzzed methods: 10
- Fuzzing inputs: 1079
- Fuzzing exceptions: 102
- Forensic methods verified: 10
- Execution artifacts: Successfully uploaded

The workflow reported one non-blocking Node.js
deprecation warning associated with the artifact
upload action.

The successful CI result confirms that the selected
regression tests passed and that the automated fuzzing
and forensic verification completed as expected.
It does not indicate that the original software is
free of defects.

### Continuous Integration Evidence

- .github/workflows/python.build.yml
- logs/github-actions-results.txt
- logs/github-actions/
- screenshots/ci-results.png

The original successful run can be accessed from the
repository's Actions tab using run ID 46799086472.

## 6. Replicating the Work

### Environment Setup

The project was developed on macOS using Python 3.12.14.
Continuous integration was executed on a GitHub-hosted
Ubuntu runner using Python 3.12.

Clone the repository:

    gh repo clone hec0059/SOLO-FALL2026-SQA
    cd SOLO-FALL2026-SQA

Create and activate a Python virtual environment:

    python3.12 -m venv .venv
    source .venv/bin/activate

Install the required Python dependencies:

    python -m pip install -r requirements-sqa.txt

Install Mike Farah's yq version 4.54.3, as used in
the GitHub Actions workflow.

On macOS, yq can also be installed using Homebrew:

    brew install yq

Verify that yq is installed:

    yq --version

### Execute Fuzz Testing and Forensics

    mkdir -p logs
    python -u fuzz.py

The program displays the fuzzing results and generates
forensic logs in logs/forensics-results.txt.

To save the fuzzing output:

    python -u fuzz.py 2>&1 | tee logs/fuzz-reproduction.txt

### Verify Forensic Logging

    head -n 10 logs/forensics-results.txt
    tail -n 10 logs/forensics-results.txt
    grep -oE 'method=[A-Za-z0-9_]+' logs/forensics-results.txt | sort -u

Count the distinct instrumented methods:

    grep -oE 'method=[A-Za-z0-9_]+' logs/forensics-results.txt | sort -u | wc -l

The expected number of distinct methods is 10.

### Execute Regression Tests

    xargs python -m unittest -v < ci-tests.txt

The expected result is 101 passing regression tests.

### Execute Continuous Integration

Open the repository's Actions tab and select the
Software Quality Assurance CI workflow.

Use Run workflow to execute it manually or push a
commit to trigger the workflow automatically.

The resulting execution logs can be downloaded from
the workflow's sqa-execution-logs artifact.

## 7. Additional Implementation Notes

A separate requirements-sqa.txt file was created to
provide dependencies compatible with Python 3.12.

Missing imports were added to main.py to allow the
original project modules to import successfully.

Credential-like material in selected original test
fixtures was sanitized before public repository
publication as a security precaution.

All 101 selected regression tests passed after these
changes.

The virtual environment and Python cache files were
excluded from version control.

## 8. Lessons Learned

Automated fuzz testing demonstrated how unexpected
inputs can expose software defects that conventional
tests may overlook.

Software forensics demonstrated the importance of
structured logging for identifying failures and
understanding program execution without exposing
sensitive input values.

Continuous integration demonstrated how automated
testing and reproducible environments can improve
software quality and detect regressions whenever
changes are introduced.
