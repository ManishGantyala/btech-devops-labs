# Experiment 01 - Event Registration Web Application

## 1. Aim

To develop a simple user registration form for an event, evolved from a client-side HTML/CSS/JavaScript implementation into a Flask-backed web application with SQLite for persistent storage.

## 2. Objective

- Create a simple user registration form for an event.
- Design the registration form using HTML and CSS.
- Provide input fields for user registration details.
- Use JavaScript for client-side input filtering.
- Introduce Flask to handle form submissions on the server side.
- Use SQLite to store registration data persistently.
- Display a registration success message after the form is submitted and saved.

## 3. Requirements

| Technology | Role |
|---|---|
| HTML | Structure of the registration form |
| CSS | Visual styling of the page |
| JavaScript | Client-side input filtering (name and phone fields) |
| Python / Flask | Backend web server; receives form data and responds |
| SQLite | File-based database for persistent registration storage |

## 4. Concept

### Original Implementation

The experiment began as a client-side application: HTML defined the form, CSS styled it, and JavaScript handled input filtering and showed a success message in the browser. No data was sent to a server or saved anywhere.

| Technology | File | Role |
|---|---|---|
| HTML | `templates/index.html` | Form structure |
| CSS | `static/style.css` | Page appearance |
| JavaScript | `static/script.js` | Input filtering (name and phone fields) |

### Current Evolution

The form now submits to a Flask backend, which saves each registration to a SQLite database and returns a success message.

```
HTML/CSS/JavaScript (browser)
        ↓
Flask backend (Python server)
        ↓
SQLite storage (registrations.db)
```

**What changed from the original:**

- The form `action` changed to `POST /register` — it now sends data to Flask
- Flask receives the data, writes it to SQLite, and redirects back to the form
- A Flash message from Flask displays the success confirmation
- JavaScript still filters the name and phone fields — unchanged

## 5. Project Structure

```text
experiment-01/
├── app.py
├── requirements.txt
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

Flask looks for HTML templates in `templates/` and static files (CSS, JS) in `static/`.

`registrations.db` is not shown above — it is created at runtime when the application initialises SQLite and is not a version-controlled source file.

## 6. Application Description

The application is a TechFest 2026 event registration form.

The registration form contains the following fields:

- Full Name
- Email
- Phone Number
- Department
- Year of Study
- Event Selection

Submitting the form sends data to Flask, which saves it to the database and displays a success message.

## 7. Implementation

### 7.1 Flask Application — app.py

Flask is a Python web framework. We use it here to receive the registration form data on the server, save it to the database, and send a response back to the browser.

**Database setup** — `init_db()` runs once when the app starts. It creates `registrations.db` and the `registrations` table if they do not already exist:

```python
def init_db():
    connection = sqlite3.connect("registrations.db")
    connection.execute("""
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            department TEXT NOT NULL,
            year TEXT NOT NULL,
            event TEXT NOT NULL
        )
    """)
    connection.commit()
    connection.close()
```

**Home route** — serves the registration form when the browser opens `/`:

```python
@app.route("/")
def home():
    return render_template("index.html")
```

**Register route** — runs when the form is submitted. Reads all six fields, inserts a row into the database, and redirects back to the form with a success message:

```python
@app.route("/register", methods=["POST"])
def register():
    name = request.form["name"]
    email = request.form["email"]
    phone = request.form["phone"]
    department = request.form["department"]
    year = request.form["year"]
    event = request.form["event"]

    connection = sqlite3.connect("registrations.db")
    connection.execute(
        "INSERT INTO registrations (name, email, phone, department, year, event) VALUES (?, ?, ?, ?, ?, ?)",
        (name, email, phone, department, year, event)
    )
    connection.commit()
    connection.close()

    flash("Registration successful!")
    return redirect(url_for("home"))
```

`flash()` stores the message for the next page load. `redirect()` sends the browser back to `/`, where the message is shown.

`app.secret_key` is required because Flask uses it to cryptographically sign the session data that holds flash messages between requests.

### 7.2 HTML Template — templates/index.html

Two changes were made from the original form:

**1. The form now submits to Flask** — `action="/register" method="POST"` sends the data to the server when Register is clicked:

```html
<form id="registrationForm" action="/register" method="POST">
```

**2. A Jinja2 block renders the flash message below the form.** Jinja2 is Flask's built-in template language — `{{ variable }}` outputs a value, `{% logic %}` runs conditions and loops:

```html
{% with messages = get_flashed_messages() %}
    {% if messages %}
        {% for message in messages %}
            <p class="success-message">{{ message }}</p>
        {% endfor %}
    {% endif %}
{% endwith %}
```

Static files are linked using Flask's `url_for` so Flask can locate them correctly regardless of where the app is running:

```html
<link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
<script src="{{ url_for('static', filename='script.js') }}"></script>
```

All form fields, structure, and layout are unchanged from the original.

### 7.3 CSS — static/style.css

The styling is unchanged from the original. One class was added to display the Flask flash message:

```css
.success-message {
    margin-top: 20px;
    padding: 12px;
    text-align: center;
    font-weight: bold;
    color: green;
    background-color: #e8f5e9;
    border: 1px solid green;
    border-radius: 5px;
}
```

### 7.4 JavaScript — static/script.js

The input-filtering logic is preserved from the original experiment. It filters the name and phone fields as the user types:

```javascript
nameInput.addEventListener("input", function () {
    this.value = this.value.replace(/[^A-Za-z ]/g, "");
});

phoneInput.addEventListener("input", function () {
    this.value = this.value.replace(/[^0-9]/g, "");
});
```

The original `event.preventDefault()` and in-page message logic have been removed — the form now submits normally to Flask, so the browser's default submission behaviour is intentionally allowed.

### 7.5 SQLite Database — registrations.db

SQLite is a file-based database built into Python — no separate database server is needed. The file `registrations.db` is created in the `experiment-01/` directory when `init_db()` runs on startup. The `CREATE TABLE IF NOT EXISTS` guard makes this safe to run on every startup — if the file and table already exist, initialisation has no effect.

**Table: `registrations`**

| Column | Type | Description |
|---|---|---|
| `id` | INTEGER | Auto-incrementing primary key |
| `name` | TEXT | Full name of the registrant |
| `email` | TEXT | Email address |
| `phone` | TEXT | Phone number |
| `department` | TEXT | Department code (e.g. `cse`, `ece`) |
| `year` | TEXT | Year of study (e.g. `1`, `2`, `3`, `4`) |
| `event` | TEXT | Event code (e.g. `web-development`, `ai-ml`) |

## 8. Registration Workflow

```
Browser (fills form and clicks Register)
        |
        | HTTP POST /register
        v
Flask — register() in app.py
        |
        | INSERT INTO registrations
        v
SQLite — registrations.db
        |
        | commit
        v
Flask — flash("Registration successful!") → redirect to /
        |
        v
Browser requests /
        |
        v
Flask — renders index.html with flash message
        |
        v
Browser displays "Registration successful!" in green box
```

## 9. Setup and Running the Application

### Step 1: Open the Experiment Directory

```bash
cd experiment-01
```

### Step 2: Create a Virtual Environment

A virtual environment keeps Flask separate from the system Python installation.

```bash
python3 -m venv .venv
```

### Step 3: Activate the Virtual Environment

```bash
source .venv/bin/activate
```

The prompt changes to show `(.venv)` when active.

### Step 4: Install Dependencies

`requirements.txt` lists the Python packages required by this experiment.

```bash
pip install -r requirements.txt
```

Observe: `Successfully installed Flask-3.1.3 ...` appears in the output.

### Step 5: Run the Application

`python app.py` is used here rather than `flask run` because `init_db()` is called inside the `if __name__ == "__main__"` block — running the file directly ensures the database is initialised before the server starts.

```bash
python app.py
```

Expected output:

```
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment.
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
 * Restarting with stat
 * Debugger is active!
 * Debugger PIN: ...
```

The Debugger PIN varies between runs.

Keep this terminal open while using the application.

### Step 6: Open the Application in a Browser

Go to:

```
http://127.0.0.1:5000
```

The TechFest 2026 Event Registration form loads.

![Registration form](Screenshots/Form.png)

### Step 7: Stop the Application

Press `Ctrl + C` in the terminal.

## 10. Verification

### Application Verification

Start the app and open `http://127.0.0.1:5000`. Verify the following:

| Check | How to verify | Expected result |
|---|---|---|
| Form loads | Open the page | All six fields and Register button visible |
| Name filtering | Type `"Test123 Student!"` into Full Name | Shows `"Test Student"` — digits and `!` removed immediately |
| Phone filtering | Type `"98765abc"` into Phone Number | Shows `"98765"` — letters removed immediately |
| Form submission | Fill all fields, click Register | Page reloads; `"Registration successful!"` appears in a green box |
| Required field validation | Leave a field empty, click Register | Browser highlights the empty field; no success message |
| Persistent storage | Submit, stop server with `Ctrl+C`, restart with `python app.py`, check database | Registration still present in the database |

![Successful registration message](Screenshots/Successful%20Registration.png)

### Database Verification

After at least one submission, open the SQLite shell:

```bash
sqlite3 registrations.db
```

Run:

```sql
SELECT * FROM registrations;
```

Each submitted registration appears as one row. Exit with:

```sql
.quit
```

## 11. Result

The TechFest 2026 event registration form was evolved from a client-side HTML/CSS/JavaScript application into a Flask-backed web application with SQLite persistence. The form collects Full Name, Email, Phone Number, Department, Year of Study, and Event. Flask handles the POST submission, stores each registration in `registrations.db`, and displays a success message. Client-side input filtering for the name and phone fields continues to operate as in the original implementation.
