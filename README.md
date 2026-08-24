# Entropy-Based Secret Detector

A lightweight Python tool that identifies potential secrets in text files using **regular expressions** and **Shannon entropy**.

The project is designed to detect strings that may represent API keys, passwords, tokens, or other random-looking values that could potentially be exposed in source code or configuration files.

## How It Works

The detector processes the input file line by line through three main stages:

### 1. Candidate Extraction

The tool uses a regular expression to identify quoted strings that are at least **16 characters long**.

It then filters out:

* URLs
* Strings ending in `.com`
* Strings containing spaces

### 2. Entropy Calculation

For each extracted candidate, the tool calculates its Shannon entropy.

The entropy is calculated based on the frequency of each character in the candidate.

The tool also calculates the theoretical maximum entropy based on the number of unique characters:

```text
max_entropy = log2(number of unique characters)
```

### 3. Secret Detection

A candidate is considered a potential secret when:

```text
entropy >= max_entropy × 0.85
```

and:

```text
max_entropy > 1
```

This means the tool looks for strings whose character distribution is relatively close to the maximum possible entropy for their character set.

## Workflow

```text
Input File
    │
    ▼
Read File Line by Line
    │
    ▼
Extract Quoted Strings ≥ 16 Characters
    │
    ▼
Filter URLs / Spaces / .com Strings
    │
    ▼
Calculate Shannon Entropy
    │
    ▼
Compare Entropy Against Threshold
    │
    ▼
Potential Secret
```

## Example

A predictable string such as:

```text
this_is_a_test_password
```

may have lower entropy because some characters occur repeatedly.

A more random-looking value such as:

```text
a8F3kL9xP2mQ7zR4
```

may produce a higher entropy score and therefore become a candidate for further investigation.

> High entropy does **not** prove that a string is a secret. It only indicates that the string has characteristics that may justify further investigation.

## Requirements

* Python 3.x
* SciPy

Install the required dependency:

```bash
pip install scipy
```

The project also uses Python's standard libraries:

* `math`
* `re`
* `collections`

## Usage

Clone the repository:

```bash
git clone https://github.com/m0-m0m4ni/entropy-based-secret-detector.git
```

Navigate to the project directory:

```bash
cd entropy-based-secret-detector
```

Run the script:

```bash
python secret_detector.py
```

The program will ask for the full path of the file you want to analyze:

```text
Enter a full path for file:
```

For example:

```text
Enter a full path for file: /home/user/project/config.py
```

If a potential secret is detected, the script prints the original line and its entropy score.

## Detection Logic

The current implementation uses an entropy threshold of **85% of the calculated maximum entropy**.

Conceptually:

```text
                    Entropy
                       │
                       ▼
              ┌─────────────────┐
              │ Calculate       │
              │ Shannon Entropy │
              └────────┬────────┘
                       │
                       ▼
              ┌─────────────────┐
              │ Calculate       │
              │ Maximum Entropy │
              └────────┬────────┘
                       │
                       ▼
             entropy >= 0.85 × max
                       │
                 ┌─────┴─────┐
                 │           │
                Yes          No
                 │           │
                 ▼           ▼
        Potential Secret    Ignore
```

## Limitations

This project is intentionally simple and has several limitations.

### False Positives

High-entropy strings are not necessarily secrets.

For example, legitimate identifiers, hashes, random values, or encoded data may be detected.

### False Negatives

Secrets that contain predictable patterns or have low character diversity may not be detected.

### File Scope

The current implementation analyzes **one text file at a time** and does not recursively scan directories or Git repositories.

### Pattern Dependency

The initial candidate extraction relies on quoted strings and a minimum length of 16 characters. Secrets that do not match this pattern may be missed.

### Candidate Aggregation

The current implementation combines extracted candidates from the same line before calculating entropy. This is a simple implementation and could be improved in future versions.


## Purpose

This project was created as a practical exploration of **entropy-based secret detection** and demonstrates how statistical analysis can be combined with pattern matching for a basic defensive security tool.

## Disclaimer

This project is intended for educational, research, and defensive security purposes.

Only scan files and repositories that you own or have explicit permission to analyze.

## Author

Mohammad
