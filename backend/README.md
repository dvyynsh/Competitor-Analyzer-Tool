# 🚀 How to Run the Competitor Analyzer Project

```

(1) Go to backend - `cd backed`
(2) Activate the virtual environment - `.\venv\Scripts\Activate`
(3) Install dependencies((Only if packages are missing)) - `pip install -r requirements.txt`
(4) Start the server - `uvicorn app.main:app --reload`
```


***

# Phase I

```
Objective - Set up the backend project and make the FastAPI server run successfully.

Open Terminal - `cd backend`

Create Virtual Environment - `python -m venv venv`    # then 'venv' folder is Created here! story begins

Activate Virtual Environment - `.\venv\Scripts\Activate`

Install FastAPI and Uvicorn - `pip install fastapi uvicorn`

Save Installed Packages - `pip freeze > requirements.txt`    # like if dont have then it automatically creates that file with all requirements so that in future anyone can run!

Run FastAPI Server - `uvicorn app.main:app --reload`

Initialize Git - `git init`
Add Files - `git add .`
First Commit - `git commit -m "Initial backend setup`
Connect GitHub Repository - `git remote add origin <repository-url>`
Push Project - `git branch -M main` `git push -u origin main`

```


***


# Phase II

```
Objective - Download the HTML source code of any website from a given URL.

Activate Virtual Environment - `cd backend` `.\venv\Scripts\Activate`

Install Requests Library - `pip install requests`

Update Requirements - `pip freeze > requirements.txt`

Create Service - created fucntion fetch_webpage(url: str)
                 Function Responsibilities:
                 Accept a website URL.
                 Send an HTTP GET request.
                 Wait up to 10 seconds.
                 Raise an exception if the request fails.
                 Return the HTML source code as a string.


Temporary Testing - Imported the function into: app/main.py
           Called:`html = fetch_webpage("https://practicepaper.in")
                   print(html[:500])`

Run Server - `uvicorn app.main:app --reload`


Parse HTML - Checked BeautifulSoup4 (`beautifulsoup4==4.15.0` already installed and listed in `requirements.txt`)

Create Service - added function extract_page_info(html: str) in app/services/scraper.py
                 Function Responsibilities:
                 Safely handle empty or non-string HTML input.
                 Parse HTML using BeautifulSoup(html, "html.parser").
                 Extract clean page title (or None if missing).
                 Extract <meta name="description"> content (or None if missing).
                 Extract all clean H1 headings as a list (or [] if none exist).
                 Return {"title": title, "meta_description": meta_description, "headings": headings}.

Local Testing - Added `if __name__ == "__main__":` block in app/services/scraper.py
                Calls fetch_webpage("https://practicepaper.in/") and extract_page_info(raw_html)
                Prints the returned dictionary

Run Local Test - `python -m app.services.scraper`

```


# Phase III

```
Objective - Turn the webpage fetching and HTML parsing logic into a FastAPI backend API.

Request Schema - Using existing `AnalyzeRequest` (url validation for http/https) in app/schemas/analyze.py
                 Added `PageInfoResponse` schema with fields: title, meta_description, headings
                 Exported `PageInfoResponse` from app/schemas/__init__.py

Export Service - Exported `extract_page_info` from app/services/__init__.py

Create API Router - created app/api/analyze.py with endpoint `POST /analyze`
                    Endpoint Responsibilities:
                    Accept `AnalyzeRequest` JSON body.
                    Call `fetch_webpage(payload.url)`.
                    Call `extract_page_info(html)`.
                    Return parsed dictionary as JSON (`title`, `meta_description`, `headings`).
                    Handle errors cleanly without exposing Python tracebacks:
                    - Invalid URL -> 400 / 422
                    - Request timeout -> 504
                    - HTTP error / connection error / request failure -> 502
                    - Unexpected parsing error -> 500

Register Router - Exported `analyze_router` from app/api/__init__.py
                  Registered `analyze_router` in app/main.py
                  Removed temporary Phase II startup test from app/main.py

Run Server - `uvicorn app.main:app --reload`

Test in Swagger UI (coolest feture of fast api) ( kindof inbuild feature similar to postman) - Open `http://127.0.0.1:8000/docs` and test `POST /analyze`

```



















* ✅ **Phase 1:** Backend Foundation
* 🚧 **Phase 2:** Website Data Collection (**Current**)
  * ✅ Fetch webpage
  * ✅ Parse HTML
  * 🔄 Build `/analyze` API endpoint (**next step**)
* ⏳ **Phase 3:** PostgreSQL Database
* ⏳ **Phase 4:** AI Analysis
* ⏳ **Phase 5:** React Frontend

<br />

<br />

<br />

