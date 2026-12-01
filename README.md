# Overview
This is a simple database schema and database interface for a hospital. The database contains tables for doctors, patients, departments, and a relation for doctors treating patients. The interface offers multiple use modes for different kinds of users.

# Installation
Step 0: Install [uv](https://docs.astral.sh/uv/getting-started/installation/) so the project can run on the right Python version to make seeding consistent

Step 1: Clone the Repository
```
git clone https://github.com/fcaza12/4402-group-project
```

Step 2: Navigate into the project
```
cd 4402-group-project
``` 

Step 3: Install dependencies
```
uv sync
```

# Using the Application User Interface
The app is started by running the main.py script.
```
uv run -m main
```

# Scripts
```
uv run -m scripts.clearDatabase # Clears the database
uv run -m scripts.reseedDatabase # Reseeds the database
uv run -m scripts.runtests # Runs tests
```

# Running Tests
The runtests script is used for running tests or you could run them with the administrator mode in the app.
```
uv run -m scripts.runtests # Runs tests
```