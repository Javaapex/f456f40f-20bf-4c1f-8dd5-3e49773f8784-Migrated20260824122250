# Test Plan – Migrated Python Project  

*(Java beans shown are the source artefacts that have been port‑to‑Python. All tests target the Python implementation.)*  


## 1. Unit Test Inventory  

| Python Module / Class | Function / Method | Test Objective | Assertions |
|-----------------------|-------------------|----------------|------------|
| `contact.py` – `Contact` | `submit()` | Generates correct status message and returns navigation outcome. | `status_message == f"Thank you, {name}. Your message about '{subject}' has been sent."`<br>`return_value == "contact"` |
| `contact.py` – `Contact` | property setters/getters (`name`, `email`, `subject`, `message`) | Verify data round‑trip. | Getter returns the exact value set. |
| `hello.py` – `Hello` | `say_hello()` | Builds greeting based on `name`. | `message == f"Hello {name}!"` |
| `hello.py` – `Hello` | property setters/getters (`name`, `message`) | Round‑trip integrity. | Same as above. |
| `home.py` – `Home` | `dashboard_message` property | Default message is correct and mutable. | `dashboard_message == "Welcome to the Application Dashboard!"` after init; after setter, returns new value. |
| `utils.py` (if any) | helper functions (e.g., email validation) | Validate edge cases. | Returns `True/False` as expected for valid/invalid inputs. |
| `app.py` – Flask/FastAPI route handlers | `POST /contact` | Returns 200 and correct JSON payload. | `response.status_code == 200`<br>`response.json()["statusMessage"]` matches `Contact.submit()` output. |
| `app.py` – route `/hello` | `GET` with query param `name` | Returns greeting JSON. | `response.json()["message"] == f"Hello {name}!"` |

*All unit tests are written with **pytest** and use fixtures for fresh object instances.*  


## 2. Automated Test Plan  

### 2.1 Integration / API Checks  

| Test Suite | Scope | Tools | Key Checks |
|------------|-------|-------|------------|
| **API Smoke** | All public endpoints (`/contact`, `/hello`, `/home`) | **pytest‑httpx** (FastAPI) or **Flask‑testing** | 200 responses, correct content‑type, JSON schema validation. |
| **Database / Persistence** (if any) | CRUD on any persisted models (e.g., contact logs) | **SQLAlchemy‑test‑fixtures** | Transaction roll‑back, data integrity, foreign‑key constraints. |
| **External Services** | Email sending stub, logging service | **responses** (HTTP mock) or **unittest.mock** | Correct request payload, proper error handling when service unavailable. |
| **Security** | CSRF token, input sanitisation | **OWASP ZAP** (automated scan) | No reflected XSS, CSRF token required on POST. |
| **Performance** | Endpoint latency under load | **locust** (small load test) | 95th percentile < 200 ms for `/contact`. |

All integration tests run in the CI pipeline after the unit suite.  

### 2.2 Regression Suite  

*Triggered on every merge to `main`.*  

1. **Full unit test run** (`pytest -q --cov=app`).  
2. **Integration test collection** (`pytest tests/integration`).  
3. **Static analysis** (`ruff`, `mypy --strict`).  
4. **Dependency‑freeze check** (`pip freeze > requirements.txt` diff).  


## 3. Manual Test Cases – Top User Flows  

| ID | Flow | Steps | Expected Result |
|----|------|-------|-----------------|
| **U1** | **Submit Contact Form** | 1. Navigate to `/contact` page.<br>2. Fill **Name**, **Email**, **Subject**, **Message**.<br>3. Click **Submit**. | Success page reloads (`/contact`).<br>Message displayed: “Thank you, *Name*. Your message about '*Subject*' has been sent.” |
| **U2** | **View Greeting** | 1. Open `/hello` page.<br>2. Enter a name in the input field.<br>3. Click **Say Hello**. | Text “Hello *Name*!” appears beneath the button. |
| **U3** | **Dashboard Overview** | 1. Log in (if auth required).<br>2. Navigate to `/home` or root URL. | Dashboard shows “Welcome to the Application Dashboard!” banner. |
| **U4** | **Invalid Email Validation** | 1. In contact form, type `invalid-email` in Email field.<br>2. Submit. | Inline validation error “Please enter a valid email address.” and form is not submitted. |
| **U5** | **CSRF Protection** | 1. Using a browser dev‑tools console, send a `POST /contact` without CSRF token. | Server returns 403 Forbidden. |

*Testers record screenshots and any console errors.*  


## 4. Version‑Migration Focus – Tests Likely to Break  

| Area | Reason for Breakage | Mitigation (Test) |
|------|---------------------|-------------------|
| **Jakarta → `javax