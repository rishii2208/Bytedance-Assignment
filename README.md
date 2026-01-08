### 1. Clone the repository

```bash
git clone <repository-url>
cd Bytedance-Assignment
```

### 2. Create a virtual environment

```bash
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up PostgreSQL

Create a PostgreSQL database:

```sql
CREATE DATABASE healthcare_db;
CREATE USER postgres WITH PASSWORD 'your-password';
GRANT ALL PRIVILEGES ON DATABASE healthcare_db TO postgres;
```

### 5. Configure environment variables

Copy the example environment file and update with your settings:

```bash
cp .env.example .env
```

Edit `.env` file with your configuration:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432
```

### 6. Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create a superuser (optional)

```bash
python manage.py createsuperuser
```

### 8. Run the development server

```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/`

## API Endpoints

### Authentication

#### Register a new user

```
POST /api/auth/register/
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "securepassword123",
  "password2": "securepassword123"
}
```

#### Login

```
POST /api/auth/login/
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "securepassword123"
}
```

Response:

```json
{
  "message": "Login successful",
  "user": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com"
  },
  "tokens": {
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
  }
}
```

### Patient Management (Authenticated)

**Note**: Include the JWT token in the Authorization header for all authenticated requests:

```
Authorization: Bearer <access_token>
```

#### Create a patient

```
POST /api/patients/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "name": "Jane Smith",
  "age": 30,
  "gender": "F",
  "contact": "+1234567890",
  "address": "123 Main St, City",
  "medical_history": "No known allergies"
}
```

#### Get all patients

```
GET /api/patients/
Authorization: Bearer <access_token>
```

#### Get a specific patient

```
GET /api/patients/<id>/
Authorization: Bearer <access_token>
```

#### Update a patient

```
PUT /api/patients/<id>/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "name": "Jane Smith Updated",
  "age": 31,
  "gender": "F",
  "contact": "+1234567890",
  "address": "456 New St, City",
  "medical_history": "Updated medical history"
}
```

#### Delete a patient

```
DELETE /api/patients/<id>/
Authorization: Bearer <access_token>
```

### Doctor Management (Authenticated)

#### Create a doctor

```
POST /api/doctors/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "name": "Dr. Sarah Johnson",
  "specialization": "CARDIOLOGY",
  "contact": "+1234567891",
  "email": "sarah.johnson@hospital.com",
  "experience_years": 10,
  "qualification": "MD, Cardiology"
}
```

#### Get all doctors

```
GET /api/doctors/
Authorization: Bearer <access_token>
```

#### Get a specific doctor

```
GET /api/doctors/<id>/
Authorization: Bearer <access_token>
```

#### Update a doctor

```
PUT /api/doctors/<id>/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "name": "Dr. Sarah Johnson Updated",
  "specialization": "CARDIOLOGY",
  "contact": "+1234567891",
  "email": "sarah.johnson@hospital.com",
  "experience_years": 11,
  "qualification": "MD, Cardiology, Board Certified"
}
```

#### Delete a doctor

```
DELETE /api/doctors/<id>/
Authorization: Bearer <access_token>
```

### Patient-Doctor Mapping (Authenticated)

#### Assign a doctor to a patient

```
POST /api/mappings/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "patient": 1,
  "doctor": 1,
  "notes": "Regular checkup scheduled"
}
```

#### Get all mappings

```
GET /api/mappings/
Authorization: Bearer <access_token>
```

#### Get all doctors assigned to a specific patient

```
GET /api/mappings/patient/<patient_id>/
Authorization: Bearer <access_token>
```

#### Remove a doctor from a patient

```
DELETE /api/mappings/<id>/
Authorization: Bearer <access_token>
```

## Model Schemas

### Patient

- `name`: String (required)
- `age`: Integer (required, 0-150)
- `gender`: Choice (M/F/O) (required)
- `contact`: String (required)
- `address`: Text (required)
- `medical_history`: Text (optional)

### Doctor

- `name`: String (required)
- `specialization`: Choice (CARDIOLOGY/NEUROLOGY/ORTHOPEDICS/PEDIATRICS/DERMATOLOGY/GENERAL/OTHER) (required)
- `contact`: String (required)
- `email`: Email (required, unique)
- `experience_years`: Integer (required, 0-70)
- `qualification`: String (required)

### PatientDoctorMapping

- `patient`: ForeignKey to Patient (required)
- `doctor`: ForeignKey to Doctor (required)
- `notes`: Text (optional)

## Security Features

- JWT-based authentication
- Password validation and hashing
- User-specific data access (patients only accessible by creator)
- CORS headers for cross-origin requests
- Environment-based configuration for sensitive data

## Testing

You can test the API endpoints using:

- **Postman**: Import the endpoints and test them
- **cURL**: Use command-line requests
- **Django REST Framework Browsable API**: Navigate to endpoints in your browser

Example with cURL:

```bash
# Register a user
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"name":"John Doe","email":"john@example.com","password":"test123456","password2":"test123456"}'

# Login
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email":"john@example.com","password":"test123456"}'
```

## Project Structure

```
Bytedance-Assignment/
├── healthcare_project/
│   ├── __init__.py
│   ├── settings.py          # Project settings
│   ├── urls.py              # Main URL configuration
│   ├── asgi.py
│   └── wsgi.py
├── api/
│   ├── __init__.py
│   ├── models.py            # Database models
│   ├── serializers.py       # DRF serializers
│   ├── views.py             # API views
│   ├── urls.py              # API URL routing
│   ├── admin.py             # Admin configuration
│   ├── apps.py
│   └── tests.py
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Admin Panel

Access the Django admin panel at `http://localhost:8000/admin/` to manage data through a web interface.

## Error Handling

The API includes comprehensive error handling:

- 400 Bad Request: Validation errors
- 401 Unauthorized: Authentication required
- 404 Not Found: Resource not found
- 500 Internal Server Error: Server errors

## License

This project is created for educational purposes as part of a technical assignment.

## Support

For issues or questions, please create an issue in the repository.
