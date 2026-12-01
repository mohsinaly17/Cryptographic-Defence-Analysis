
# Cryptographic Defence Analysis

## Project Overview

This project was developed for Assessment 04 as part
of a Master's programme in Cybersecurity.

The project evaluates password recovery resistance
through controlled dictionary and brute-force
experiments using a self-generated synthetic dataset.

## Algorithms Evaluated

- MD5-crypt
- SHA-512-crypt
- YESCRYPT

## Technologies Used

- Kali Linux
- John the Ripper
- Python
- Pandas
- Streamlit
- Plotly
- Git and GitHub

## Experimental Overview

- 12 synthetic password hashes
- 3 hashing algorithms
- 4 password profiles
- 15 experimental runs
- 24 experimental result records
- Configured time limit of 300 seconds per run

## Experimental Results

| Algorithm | Dictionary | Brute-force |
|---|---:|---:|
| MD5-crypt | 25% | 100% |
| SHA-512-crypt | 25% | 50% |
| YESCRYPT | 25% | 25% |

These percentages represent overall recovery rates
within the experimental dataset.

## Dashboard Features

- Interactive algorithm and attack filters
- Overall and eligible recovery rates
- Execution duration analysis
- Experimental results table
- CSV export
- Experimental limitations
- Defensive security recommendations

## Installation

Create and activate a Python virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Launch the dashboard:

    streamlit run dashboard/app.py

## Experimental Limitations

The results are specific to the synthetic dataset
and virtual machine environment. Some execution
durations exceeded the configured time limit.
Password profile inconsistencies and unverified
classifications are documented in results/limitations.txt.

## Ethical Considerations

All experiments were conducted in a controlled
educational environment using synthetic data.

Raw hashes, plaintext passwords, wordlists and
private recovery files are excluded from this repository.

The dashboard is a read-only analytical tool and
does not execute password recovery attacks.

## Academic Purpose

Assessment 04 - Cryptographic Defence Analysis
