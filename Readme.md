From inside `app/` folder:

```bash
cd app
pip install -r requirements.txt
uvicorn main:app --reload
```

Then open: `http://127.0.0.1:8000`
Docs (auto-generated): `http://127.0.0.1:8000/docs`

If `uvicorn` command not found, use:

```bash
python -m uvicorn main:app --reload
```

If you're using the `.venv` shown in your explorer, activate it first:

```bash
# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

then run the uvicorn command.

###

First error is that we have to always keep the .github file at the root location
