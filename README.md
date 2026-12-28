
# Python Development - Expense Tracker

## Project Description
A command-line based Expense Tracker developed using Python.

## Features
- Add daily expenses
- Store expenses in CSV format
- View all expenses
- Generate monthly expense summaries
- Category-wise expense analysis
- Input validation for dates and amounts

## Technologies Used
- Python
- CSV
- Argparse
- Pytest

## Installation

Install the required packages:

pip install -r requirements.txt

## Usage

Add an expense:

python tracker.py add --date 2026-12-25 --category Food --amount 150 --note "Lunch"

View expenses:

python tracker.py list

Monthly summary:

python tracker.py summary --month 2026-12

## Run Tests

pytest -v

## Author
Python Development Intern
