

***

# Running FastAPI with Uvicorn

## Install dependencies

Make sure you have Python and pip installed, then run:

```
pip install -r requirements.txt
```

This installs FastAPI, Uvicorn, Google Cloud Vision client, OpenAI, and multipart support needed for your app.

add this key in main.py file 


## Start the server

To run your FastAPI app with auto-reload on code changes (for development), use this command:

```
uvicorn main:app --reload
```

Explanation:
- `main`: Python file name (without `.py`) containing your FastAPI app instance.
- `app`: FastAPI app object inside that file (e.g. `app = FastAPI()`).
- `--reload`: Automatically reload the server when code changes (for development only).

Your API will be available at [http://localhost:8000](http://localhost:8000), and interactive docs at [http://localhost:8000/docs](http://localhost:8000/docs).

***


