# Ledger Lite 

A lightweight, pure Python CLI personal ledger tool built with standard library only. 

## Features
- **Add Transactions**: Record your daily expenses with date, amount, category, and notes.
- **List & Filter**: View all transactions or filter them by month.
- **Summary**: Generate a summary report by category for a specific month.
- **Data Persistence**: All data is safely stored locally in JSON format.

## Tech Stack
- **Language**: Python 3.10+
- **Architecture**: Layered architecture (CLI / Services / Domain / Storage)
- **Testing**: Pytest (100% test coverage on core logic)
- **Packaging**: Standard `pyproject.toml` with Hatchling

## Installation & Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/llf001/ledger-lite.git
   cd ledger-lite