# SQLite3 Connection — CSV to SQLite with Python

A beginner-friendly Python project demonstrating how to create an SQLite database, load data from a CSV file into it, and run basic SQL queries using `sqlite3` and `pandas`.

## Project Structure

```
SQLITE/
├── db_code.py        # Main Python script
├── INSTRUCTOR.csv    # Source data (14 instructor records)
├── STAFF.db          # SQLite database (auto-generated on run)
└── ReadMe.md
```

## Dataset

`INSTRUCTOR.csv` contains HR records with the following columns:

| Column  | Description              |
|---------|--------------------------|
| ID      | Unique identifier        |
| FNAME   | First name               |
| LNAME   | Last name                |
| CITY    | City of residence        |
| CCODE   | Country code (CA/US/IN)  |

The file ships with **14 instructor records** spanning Canada, the United States, and India.

## What the Script Does

1. **Connects** to (or creates) a local SQLite database file `STAFF.db`.
2. **Loads** `INSTRUCTOR.csv` into a table called `INSTRUCTOR`, replacing it if it already exists.
3. **Runs basic queries**:
   - Select all rows
   - Select only first names
   - Count total entries
4. **Appends** a new record (John Doe, Paris, FR) to the table.
5. **Closes** the connection.

## Prerequisites

- Python 3.x
- `pandas` library

Install the dependency with:

```bash
pip install pandas
```

## Usage

```bash
python db_code.py
```

The script will print each query and its result to the console, and the `STAFF.db` file will be created/updated in the same directory.

## Example Output

```
   ID   FNAME      LNAME       CITY CCODE
0   1     Rav      Ahuja    TORONTO    CA
1   2    Raul      Chong    Markham    CA
...
Table is ready
SELECT * FROM INSTRUCTOR
...
New data appended successfully
```

