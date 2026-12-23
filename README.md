# Flask starter for Dmaap

A small Python web app built with [Flask](https://flask.palletsprojects.com) and served by [gunicorn](https://gunicorn.org): a page, a JSON route and a health check. Ready to run on [Dmaap](https://dmaap.com).

[![Deploy on Dmaap](https://app.dmaap.com/button.svg)](https://app.dmaap.com/new?repo=https://github.com/dmaap-com/starter-python-flask)

## Deploy it

**With the button above.** It deploys this repository into your own Dmaap account. Sign in (or sign up) with your e-mail address, check what will be created, and click *Deploy*. Your app gets an address like `https://web-starter-python-flask.dmaap.app`.

**From your AI coding tool.** Clone this repository, open the folder in Claude Code, Codex, Cursor or VS Code, and paste:

```text
Read https://app.dmaap.com/docs/deploy-with-ai.md and deploy this project on dmaap.com
```

It asks for your e-mail address and the code Dmaap mails you, and puts the app online without leaving the chat. Nothing to install.

**As your own copy.** Click *Use this template* on GitHub to make a repository of your own, change it, and deploy that. Or deploy the folder with the `dmaap` command:

```sh
curl -fsSL https://app.dmaap.com/install.sh | sh     # Windows: powershell -c "irm https://app.dmaap.com/install.ps1 | iex"
dmaap login
dmaap up -p mysite -s web
```

## Run it on your computer

Needs Python 3.10 or newer.

```sh
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
flask --app main run --debug
```

Then open http://localhost:5000. (gunicorn runs on Linux and macOS; on Windows use the `flask run` command above.)

## What is in it

| File | What it does |
|---|---|
| `main.py` | The app: `/` (a page), `/api/hello` (JSON) and `/health` |
| `templates/index.html` | The page's HTML |
| `requirements.txt` | Flask and gunicorn, with fixed versions |
| `Procfile` | `web: gunicorn main:app --bind 0.0.0.0:$PORT`, how Dmaap starts the app |
| `platform.json` | Tells Dmaap to use `/health` as the health check |

Dmaap finds `requirements.txt`, installs the packages and starts the `web:` command from the `Procfile`. gunicorn listens on all addresses (`0.0.0.0`) and on the port in `PORT`, which Dmaap sets. Before it sends visitors to a new version, Dmaap waits until `/health` answers.

If you rename `main.py` or the `app` variable, change `main:app` in the `Procfile` to match.

## Next steps

- **A database:** create Postgres with `dmaap db create -p mysite --kind postgres db` (or *New database* in the dashboard), attach it with `dmaap db attach -p mysite db -s web`, and read `DATABASE_URL` in your code. See [Databases](https://app.dmaap.com/docs/databases). The [FastAPI + Postgres starter](https://github.com/dmaap-com/starter-fastapi-postgres) shows a Python app with a database and migrations.
- **Your own domain:** [Custom domains](https://app.dmaap.com/docs/custom-domains).
- **Deploy on every push:** connect your repository, see [Deploy from GitHub](https://app.dmaap.com/docs/deploy-github).

## License

MIT. Flask and gunicorn are under their own licenses.
