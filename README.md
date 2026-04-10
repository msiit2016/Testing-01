# Simple REST API with FastAPI

This is a basic REST API built using FastAPI and Python.

## Installation

1. Create a virtual environment:
   ```
   python3 -m venv venv
   ```

2. Activate the virtual environment:
   ```
   source venv/bin/activate
   ```

3. Install the dependencies:
   ```
   pip install -r requirements.txt
   ```

## Running the API

1. Activate the virtual environment (if not already):
   ```
   source venv/bin/activate
   ```

2. Run the server with:
   ```
   uvicorn main:app --reload
   ```

The API will be available at `http://127.0.0.1:8000`

## Endpoints

- `GET /`: Welcome message
- `GET /items/{item_id}`: Get an item by ID (optional query param `q`)
- `POST /items/`: Create a new item (expects JSON body)

## Documentation

Visit `http://127.0.0.1:8000/docs` for interactive API documentation provided by FastAPI.

## Troubleshooting

- Ensure Python 3.7+ is installed.
- If port 8000 is in use, change it with `--port 8001`.
- Make sure to activate the virtual environment before running commands.