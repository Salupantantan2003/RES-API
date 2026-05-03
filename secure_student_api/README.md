# Secure Student Records API
### Lab Activity — Module 4: Security Integrated Systems

---

## Quick Start (VS Code)

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create groups and sample users (Part B)
```bash
python manage.py shell < setup_groups.py
```

### 4. Start the server
```bash
python manage.py runserver
```

---

## Part E: Testing with Postman

### Step 1 — Get JWT Token
| Field | Value |
|-------|-------|
| Method | POST |
| URL | http://127.0.0.1:8000/api/token/ |
| Body (JSON) | `{"username": "admin_user", "password": "Admin@1234"}` |

Copy the `access` token from the response.

### Step 2 — Access Protected Endpoint
| Field | Value |
|-------|-------|
| Method | GET |
| URL | http://127.0.0.1:8000/api/student-records/ |
| Header | `Authorization: Bearer <your_token>` |

---

## Sample Users

| Role    | Username      | Password      |
|---------|---------------|---------------|
| Admin   | admin_user    | Admin@1234    |
| Faculty | faculty_user  | Faculty@1234  |
| Student | student_user  | Student@1234  |

---

## API Endpoints

| Method | Endpoint | Admin | Faculty | Student |
|--------|----------|-------|---------|---------|
| GET    | /api/student-records/ | ✅ All | ✅ All | ✅ Own only |
| POST   | /api/student-records/ | ✅ | ❌ 403 | ❌ 403 |
| PUT/PATCH | /api/student-records/{id}/ | ✅ | ✅ | ❌ 403 |
| DELETE | /api/student-records/{id}/ | ✅ | ❌ 403 | ❌ 403 |
| POST   | /api/token/ | ✅ | ✅ | ✅ |
| POST   | /api/token/refresh/ | ✅ | ✅ | ✅ |

---

## Project Structure

```
secure_student_api/
├── manage.py
├── requirements.txt
├── setup_groups.py          # Part B: creates Groups + sample users
├── README.md
├── student_api/
│   ├── settings.py          # Part A: JWT + DRF config
│   └── urls.py              # Token + records routes
└── records/
    ├── models.py            # Part C: StudentRecord model
    ├── permissions.py       # Part D: IsAdminUser, IsAdminOrFaculty
    ├── views.py             # Part D: StudentRecordViewSet
    ├── serializers.py
    ├── urls.py
    └── admin.py
```
