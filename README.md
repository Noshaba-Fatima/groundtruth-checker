# Grounded Checker

A lightweight, dependency-free Python tool that verifies AI-generated answers against reference documents, identifying supported, partially supported, unsupported, and contradicted claims.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-Zero-2EA44F?style=for-the-badge)
![Interface](https://img.shields.io/badge/Interface-CLI%20%26%20JSON-F59E0B?style=for-the-badge&logo=gnubash&logoColor=white)
![Testing](https://img.shields.io/badge/Testing-unittest-8B5CF6?style=for-the-badge)
![Verification](https://img.shields.io/badge/Approach-Deterministic%20Checks-06B6D4?style=for-the-badge)
![External APIs](https://img.shields.io/badge/External%20APIs-None-DC2626?style=for-the-badge)

## Overview

AI-generated answers can sound convincing while introducing information that is not present in their source documents. This is particularly problematic in applications such as customer support, where responses must remain consistent with official policies.

**Grounded Checker** addresses this problem through a simple deterministic verification approach. It compares each sentence in an AI-generated answer against a reference document and assigns a verdict based on textual evidence.

The project is designed to be lightweight, transparent, reproducible, and easy to run without external APIs or third-party dependencies.

## Features

- **Sentence-Level Verification:** Evaluates individual answer sentences against reference text.
- **Four Verdict Categories:** Classifies statements as supported, partial, unsupported, or contradicted.
- **Evidence Matching:** Returns the closest matching reference sentence when available.
- **Contradiction Detection:** Identifies simple negation and numerical changes.
- **Deterministic Logic:** Produces consistent results without relying on external AI models.
- **CLI Interface:** Supports verification through command-line arguments.
- **JSON Output:** Returns structured verification results.
- **Automated Tests:** Covers demonstration scenarios, contradictions, and empty inputs.

## How It Works

The checker follows a deterministic text-comparison pipeline:

1. **Sentence Segmentation:** Splits the reference document and generated answer into individual sentences.
2. **Text Normalization:** Converts text to lowercase and extracts word sequences.
3. **Exact Matching:** Identifies identical statements as `supported`.
4. **Contradiction Detection:** Checks for simple negation or numerical differences.
5. **Token Overlap Analysis:** Compares meaningful non-stopword tokens to identify potential partial matches.
6. **Verdict Assignment:** Classifies each answer sentence and provides the closest reference sentence when available.

## Verdict Categories

| Verdict | Meaning |
|---|---|
| `supported` | The statement exactly matches a sentence in the reference document. |
| `partial` | The statement shares meaningful tokens with a reference sentence but is not an exact match. |
| `unsupported` | The statement has insufficient lexical overlap with the reference. |
| `contradicted` | A simple negation or numerical difference is detected. |

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.10+ | Core implementation |
| Python Standard Library | Text processing and comparison |
| argparse | Command-line interface |
| JSON | Structured verification output |
| unittest | Automated testing |

## Project Structure

```text
groundtruth-checker/
│
├── grounded.py
├── test_grounded.py
├── README.md
├── reference.txt
└── answer.txt
```

## Getting Started

### Prerequisites

- Python 3.10 or newer
- No additional dependencies required

### Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/groundtruth-checker.git
```

Navigate to the project directory:

```bash
cd groundtruth-checker
```

### Run the Demo

Execute the built-in demonstration:

```bash
python grounded.py demo
```

### Verify Custom Documents

Provide a reference document and an AI-generated answer:

```bash
python grounded.py check reference.txt answer.txt
```

The checker reads both UTF-8 files and returns structured JSON containing the verdict and matching reference sentence for each answer sentence.

### Run Tests

Execute the test suite:

```bash
python -m unittest -v
```

## Example Scenarios

The built-in demonstration covers three verification scenarios:

**1. Supported Statement**

An answer directly matches information available in the reference policy.

**2. Unsupported Statement**

An answer introduces an additional benefit, such as an unmentioned gift, that the reference document does not contain.

**3. Partially Supported Statement**

An answer combines a valid policy detail with an additional unsupported shipping benefit.

Additional tests cover simple contradictions and empty inputs.

## Limitations

The current implementation relies on deterministic lexical comparison rather than semantic language understanding.

- Paraphrased statements may not be recognized as supported.
- Partial token overlap does not guarantee factual support.
- Unrelated sentences may share keywords and produce false matches.
- Numerical differences do not always represent genuine contradictions.
- Compound sentences containing multiple claims receive a single verdict.
- Sentence segmentation may not handle abbreviations accurately.
- Missing mandatory information and policy exceptions are not evaluated.

## Future Improvements

- Break compound sentences into atomic claims.
- Introduce semantic similarity for paraphrase detection.
- Improve contradiction detection using contextual analysis.
- Identify mandatory information omitted from generated answers.
- Evaluate performance against a manually labelled dataset.

## Design Reflection

The implementation prioritizes simplicity, transparency, and reproducibility over complex semantic reasoning.

**One improvement I would prioritize:** Splitting compound sentences into individual claims and mapping each claim to supporting evidence. This would make mixed answers easier to evaluate and provide more precise explanations for each verdict.

---

**Built with Python. Focused on transparent and deterministic AI answer verification.**
