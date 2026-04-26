# Async Multi-API Aggregator

## Overview
This Python script demonstrates asynchronous API aggregation by concurrently fetching data from multiple external APIs. It retrieves a cat fact and a random joke, processes the responses, and prints the results to the console.

## Features
- Asynchronous HTTP requests using `httpx` for high performance
- Concurrent API calls to reduce total execution time
- Error handling for HTTP failures
- Simple response parsing and formatting

## Requirements
- Python 3.7+
- `httpx` library (install with `pip install httpx`)

## Installation
1. Ensure Python 3.7 or higher is installed
2. Install dependencies:
   ```
   pip install httpx
   ```
   ```
   powershell
   python -m pip install -r requirements.txt
   ```
   If you do not have `requirements.txt` installed, install `requests` directly:
   
   ```
   powershell
   python -m pip install requests
   ```
## Usage
Run the script directly:
```
python async-multi-api-aggregator.py
```

The script will output a cat fact and a random joke.

## Code Structure

### Imports
- `asyncio`: For asynchronous programming and concurrency
- `httpx`: For making asynchronous HTTP requests

### Functions

#### `fetch(client, url)`
- **Purpose**: Fetches JSON data from a given URL using the provided HTTP client
- **Parameters**:
  - `client`: An `httpx.AsyncClient` instance
  - `url`: The API endpoint URL to fetch from
- **Returns**: Parsed JSON response from the API

#### `main()`
- **Purpose**: Main asynchronous function that orchestrates the API calls
- **Logic**:
  1. Defines a list of API URLs (cat fact and joke APIs)
  2. Creates an `httpx.AsyncClient` context manager
  3. Uses `asyncio.gather()` to concurrently execute `fetch()` for all URLs
  4. Processes each result based on its structure:
     - Cat facts have a 'fact' key
     - Jokes have 'setup' and 'punchline' keys
  5. Prints formatted results to console
- **Error Handling**: Catches `httpx.HTTPError` and prints error messages

### Execution
The script uses `asyncio.run(main())` to execute the main coroutine, starting the asynchronous event loop.

## Example Output
```
Cat Fact: Cats have over 20 muscles that control their ears.
Joke: Why don't scientists trust atoms? - Because they make up everything!
```

## APIs Used
- [Cat Fact API](https://catfact.ninja/fact): Provides random cat facts
- [Official Joke API](https://official-joke-api.appspot.com/random_joke): Provides random jokes

## Notes
- The script assumes the APIs return JSON in the expected format
- Network connectivity is required for the script to function
- This is a demonstration of async programming concepts and can be extended for more complex API aggregation scenarios