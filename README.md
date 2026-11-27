
# Hindi Comics Digital Library

A web-based digital catalogue designed to organise and manage physical Hindi comic collections.

## Project Overview

The Hindi Comics Digital Library helps collectors maintain a searchable digital record of their physical comic collections.

The application currently supports:
- Adding comic records
- Searching comics by Hindi title
- Searching by English title and transliteration
- Searching by publisher, series and character
- Storing comic information in an SQLite database

## Technology Stack

- **Backend:** Python and Flask
- **Database:** SQLite
- **Frontend:** HTML
- **Version Control:** Git and GitHub

## Project Structure

```text
Hindi Comics Digital Library/
├── docs/
├── instance/
├── static/
├── templates/
│   ├── add_comic.html
│   ├── index.html
│   └── search.html
├── app.py
├── seed_data.py
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git https://github.com/Waluscha/Hindi-Comics-Digital-Library.git
cd Hindi-Comics-Digital-Library
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

Open the following address in your browser:

http://127.0.0.1:5000

The SQLite database is created automatically when the application starts.

## Adding Sample Data

To insert the sample comic records, run:

```bash
python seed_data.py
```

The script avoids inserting sample titles that already exist.

## Documentation

Additional project documentation is available in the `docs/` folder:

- `database_design.md`
- `technology_comparison.md`

## Current Development Status

The initial prototype supports adding and searching comic records. Further features, including physical copy management, cover images, duplicate detection and collection statistics, are planned for subsequent development.

## Author

Developed as a software development project.
