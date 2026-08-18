```markdown
DevTrack

A minimal Django backend for tracking engineering issues — bugs, priorities, and statuses, similar to a stripped-down GitHub Issues.

How to Run:

1. Clone the repository:
```

git clone  
cd devtrack-project

```
2. Create and activate a virtual environment:
```

python -m venv venv  
venv\Scripts\activate # Windows  
source venv/bin/activate # Mac/Linux

```
3. Install Django:
```

pip install django

```
4. Run migrations:
```

python manage.py migrate

```
5. Start the server:
```

python manage.py runserver

```
6. The API is now available at `http://127.0.0.1:8000/api/`
```



### Step 4 -"Endpoints" section

```markdown
Endpoints

| Method | Endpoint                    | Description                                  |
|--------|------------------------------|-----------------------------------------------|
| POST   | `/api/reporters/`            | Create a new reporter                          |
| GET    | `/api/reporters/`            | Get all reporters                              |
| GET    | `/api/reporters/?id=1`       | Get a single reporter by ID                    |
| POST   | `/api/issues/`               | Create a new issue                             |
| GET    | `/api/issues/`               | Get all issues                                 |
| GET    | `/api/issues/?id=1`          | Get a single issue by ID                       |
| GET    | `/api/issues/?status=open`   | Get all issues filtered by status              |

### Sample POST /api/issues/ request
```json
{
  "id": 1,
  "title": "Login button not working on mobile",
  "description": "Users on iOS 17 cannot tap the login button",
  "status": "open",
  "priority": "critical",
  "reporter_id": 1
}
```

### Sample response (201 Created)

```json
{
  "id": 1,
  "title": "Login button not working on mobile",
  "description": "Users on iOS 17 cannot tap the login button",
  "status": "open",
  "priority": "critical",
  "reporter_id": 1,
  "message": "[URGENT] Login button not working on mobile — needs immediate attention"
}
```

```

```

### Step 5 — "Design Decision"

I used `@csrf_exempt` on both `reporters_view` and `issues_view` because this API is   
tested via Postman (an external client), not through Django's own HTML forms — so   
there's no CSRF token available to send, and Django's built-in CSRF protection is   
designed for browser-based form submissions, not for a token-less JSON API like this one.  


### Step 6 —  Postman screenshots

### Reporter — Success (201 Created)

![reporter success](project_ss/reporter-success.png)

### Issue — Success (201 Created)

![issue success](project_ss/issue-success.png)

### Issue — Failure (400/404)

![issue failure](project_ss/issue-failure.png)