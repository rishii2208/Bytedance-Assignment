## Setup

1. Import these requests into Postman
2. Create an environment variable `base_url` = `http://localhost:8000`
3. Create an environment variable `token` to store your JWT access token

## API Endpoints

### 1. Register a User

**POST** `{{base_url}}/api/auth/register/`

```json
{
  "name": "John Doe",
  "email": "john.doe@example.com",
  "password": "SecurePass123!",
  "password2": "SecurePass123!"
}
```

**Expected Response** (201 Created):

```json
{
  "message": "User registered successfully",
  "user": {
    "id": 1,
    "name": "John Doe",
    "email": "john.doe@example.com"
  },
  "tokens": {
    "refresh": "eyJ0eXAiOiJKV1QiLC...",
    "access": "eyJ0eXAiOiJKV1QiLC..."
  }
}
```

### 2. Login

**POST** `{{base_url}}/api/auth/login/`

```json
{
  "email": "john.doe@example.com",
  "password": "SecurePass123!"
}
```

**Expected Response** (200 OK):

```json
{
  "message": "Login successful",
  "user": {
    "id": 1,
    "name": "John Doe",
    "email": "john.doe@example.com"
  },
  "tokens": {
    "refresh": "eyJ0eXAiOiJKV1QiLC...",
    "access": "eyJ0eXAiOiJKV1QiLC..."
  }
}
```

**After login, copy the access token and use it in the Authorization header for subsequent requests.**

---

## Patient Management APIs

### 3. Create a Patient

**POST** `{{base_url}}/api/patients/`

**Headers:**

```
Authorization: Bearer {{token}}
Content-Type: application/json
```

**Body:**

```json
{
  "name": "Jane Smith",
  "age": 35,
  "gender": "F",
  "contact": "+1234567890",
  "address": "123 Main Street, New York, NY 10001",
  "medical_history": "Allergic to penicillin. History of asthma."
}
```

**Expected Response** (201 Created):

```json
{
  "message": "Patient created successfully",
  "patient": {
    "id": 1,
    "name": "Jane Smith",
    "age": 35,
    "gender": "F",
    "contact": "+1234567890",
    "address": "123 Main Street, New York, NY 10001",
    "medical_history": "Allergic to penicillin. History of asthma.",
    "created_by": 1,
    "created_by_name": "John Doe",
    "created_at": "2026-01-07T10:30:00Z",
    "updated_at": "2026-01-07T10:30:00Z"
  }
}
```

### 4. Get All Patients

**GET** `{{base_url}}/api/patients/`

**Headers:**

```
Authorization: Bearer {{token}}
```

**Expected Response** (200 OK):

```json
{
  "count": 2,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "Jane Smith",
      "age": 35,
      "gender": "F",
      "contact": "+1234567890",
      "address": "123 Main Street, New York, NY 10001",
      "medical_history": "Allergic to penicillin. History of asthma.",
      "created_by": 1,
      "created_by_name": "John Doe",
      "created_at": "2026-01-07T10:30:00Z",
      "updated_at": "2026-01-07T10:30:00Z"
    }
  ]
}
```

### 5. Get a Specific Patient

**GET** `{{base_url}}/api/patients/1/`

**Headers:**

```
Authorization: Bearer {{token}}
```

### 6. Update a Patient

**PUT** `{{base_url}}/api/patients/1/`

**Headers:**

```
Authorization: Bearer {{token}}
Content-Type: application/json
```

**Body:**

```json
{
  "name": "Jane Smith Updated",
  "age": 36,
  "gender": "F",
  "contact": "+1234567890",
  "address": "456 New Street, New York, NY 10002",
  "medical_history": "Allergic to penicillin. History of asthma. Recent checkup completed."
}
```

### 7. Delete a Patient

**DELETE** `{{base_url}}/api/patients/1/`

**Headers:**

```
Authorization: Bearer {{token}}
```

**Expected Response** (200 OK):

```json
{
  "message": "Patient deleted successfully"
}
```

---

## Doctor Management APIs

### 8. Create a Doctor

**POST** `{{base_url}}/api/doctors/`

**Headers:**

```
Authorization: Bearer {{token}}
Content-Type: application/json
```

**Body:**

```json
{
  "name": "Dr. Sarah Johnson",
  "specialization": "CARDIOLOGY",
  "contact": "+1987654321",
  "email": "sarah.johnson@hospital.com",
  "experience_years": 15,
  "qualification": "MD, Cardiology, Board Certified"
}
```

**Specialization Options:**

- CARDIOLOGY
- NEUROLOGY
- ORTHOPEDICS
- PEDIATRICS
- DERMATOLOGY
- GENERAL
- OTHER

**Expected Response** (201 Created):

```json
{
  "message": "Doctor created successfully",
  "doctor": {
    "id": 1,
    "name": "Dr. Sarah Johnson",
    "specialization": "CARDIOLOGY",
    "contact": "+1987654321",
    "email": "sarah.johnson@hospital.com",
    "experience_years": 15,
    "qualification": "MD, Cardiology, Board Certified",
    "created_by": 1,
    "created_by_name": "John Doe",
    "created_at": "2026-01-07T11:00:00Z",
    "updated_at": "2026-01-07T11:00:00Z"
  }
}
```

### 9. Get All Doctors

**GET** `{{base_url}}/api/doctors/`

**Headers:**

```
Authorization: Bearer {{token}}
```

### 10. Get a Specific Doctor

**GET** `{{base_url}}/api/doctors/1/`

**Headers:**

```
Authorization: Bearer {{token}}
```

### 11. Update a Doctor

**PUT** `{{base_url}}/api/doctors/1/`

**Headers:**

```
Authorization: Bearer {{token}}
Content-Type: application/json
```

**Body:**

```json
{
  "name": "Dr. Sarah Johnson",
  "specialization": "CARDIOLOGY",
  "contact": "+1987654321",
  "email": "sarah.johnson@hospital.com",
  "experience_years": 16,
  "qualification": "MD, Cardiology, Board Certified, Fellow of ACC"
}
```

### 12. Delete a Doctor

**DELETE** `{{base_url}}/api/doctors/1/`

**Headers:**

```
Authorization: Bearer {{token}}
```

---

## Patient-Doctor Mapping APIs

### 13. Assign a Doctor to a Patient

**POST** `{{base_url}}/api/mappings/`

**Headers:**

```
Authorization: Bearer {{token}}
Content-Type: application/json
```

**Body:**

```json
{
  "patient": 1,
  "doctor": 1,
  "notes": "Regular monthly checkup scheduled for cardiac monitoring"
}
```

**Expected Response** (201 Created):

```json
{
  "message": "Doctor assigned to patient successfully",
  "mapping": {
    "id": 1,
    "patient": 1,
    "patient_name": "Jane Smith",
    "doctor": 1,
    "doctor_name": "Dr. Sarah Johnson",
    "doctor_specialization": "CARDIOLOGY",
    "assigned_date": "2026-01-07T11:30:00Z",
    "notes": "Regular monthly checkup scheduled for cardiac monitoring",
    "created_by": 1,
    "created_by_name": "John Doe"
  }
}
```

### 14. Get All Mappings

**GET** `{{base_url}}/api/mappings/`

**Headers:**

```
Authorization: Bearer {{token}}
```

### 15. Get All Doctors Assigned to a Specific Patient

**GET** `{{base_url}}/api/mappings/patient/1/`

**Headers:**

```
Authorization: Bearer {{token}}
```

**Expected Response** (200 OK):

```json
{
  "patient": {
    "id": 1,
    "name": "Jane Smith"
  },
  "doctors": [
    {
      "id": 1,
      "patient": 1,
      "patient_name": "Jane Smith",
      "doctor": 1,
      "doctor_name": "Dr. Sarah Johnson",
      "doctor_specialization": "CARDIOLOGY",
      "assigned_date": "2026-01-07T11:30:00Z",
      "notes": "Regular monthly checkup scheduled for cardiac monitoring",
      "created_by": 1,
      "created_by_name": "John Doe"
    }
  ]
}
```

### 16. Remove a Doctor from a Patient

**DELETE** `{{base_url}}/api/mappings/1/`

**Headers:**

```
Authorization: Bearer {{token}}
```

**Expected Response** (200 OK):

```json
{
  "message": "Doctor removed from patient successfully"
}
```

---

## Error Response Examples

### 400 Bad Request

```json
{
  "name": ["This field is required."],
  "age": ["Age must be between 0 and 150."]
}
```

### 401 Unauthorized

```json
{
  "detail": "Authentication credentials were not provided."
}
```

or

```json
{
  "error": "Invalid credentials"
}
```

### 404 Not Found

```json
{
  "detail": "Not found."
}
```

---

## Testing Workflow

1. **Register a user** using endpoint #1
2. **Login** using endpoint #2 and save the access token
3. **Create a doctor** using endpoint #8
4. **Create a patient** using endpoint #3
5. **Assign the doctor to the patient** using endpoint #13
6. **Retrieve the patient's doctors** using endpoint #15
7. Test other CRUD operations as needed

## Notes

- All authenticated endpoints require the `Authorization: Bearer <token>` header
- Token expires after 5 hours (configurable in settings)
- Each user can only access their own patients
- All users can see all doctors (shared resource)
- Patient-doctor mappings are user-specific
