from rest_framework import serializers
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from .models import Patient, Doctor, PatientDoctorMapping


class UserRegistrationSerializer(serializers.ModelSerializer):
    """Serializer for user registration"""
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)
    name = serializers.CharField(required=True)
    
    class Meta:
        model = User
        fields = ('email', 'name', 'password', 'password2')
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        
        if User.objects.filter(email=attrs['email']).exists():
            raise serializers.ValidationError({"email": "Email already exists."})
        
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        name = validated_data.pop('name')
        
        user = User.objects.create(
            username=validated_data['email'],
            email=validated_data['email'],
            first_name=name
        )
        user.set_password(validated_data['password'])
        user.save()
        
        return user


class UserLoginSerializer(serializers.Serializer):
    """Serializer for user login"""
    email = serializers.EmailField(required=True)
    password = serializers.CharField(required=True, write_only=True)


class PatientSerializer(serializers.ModelSerializer):
    """Serializer for Patient model"""
    created_by_name = serializers.CharField(source='created_by.first_name', read_only=True)
    
    class Meta:
        model = Patient
        fields = [
            'id', 'name', 'age', 'gender', 'contact', 'address', 
            'medical_history', 'created_by', 'created_by_name', 
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_by', 'created_at', 'updated_at']
    
    def validate_age(self, value):
        if value < 0 or value > 150:
            raise serializers.ValidationError("Age must be between 0 and 150.")
        return value
    
    def validate_contact(self, value):
        if not value.replace('+', '').replace('-', '').replace(' ', '').isdigit():
            raise serializers.ValidationError("Invalid contact number format.")
        return value


class DoctorSerializer(serializers.ModelSerializer):
    """Serializer for Doctor model"""
    created_by_name = serializers.CharField(source='created_by.first_name', read_only=True)
    
    class Meta:
        model = Doctor
        fields = [
            'id', 'name', 'specialization', 'contact', 'email', 
            'experience_years', 'qualification', 'created_by', 
            'created_by_name', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_by', 'created_at', 'updated_at']
    
    def validate_experience_years(self, value):
        if value < 0 or value > 70:
            raise serializers.ValidationError("Experience years must be between 0 and 70.")
        return value
    
    def validate_contact(self, value):
        if not value.replace('+', '').replace('-', '').replace(' ', '').isdigit():
            raise serializers.ValidationError("Invalid contact number format.")
        return value


class PatientDoctorMappingSerializer(serializers.ModelSerializer):
    """Serializer for Patient-Doctor mapping"""
    patient_name = serializers.CharField(source='patient.name', read_only=True)
    doctor_name = serializers.CharField(source='doctor.name', read_only=True)
    doctor_specialization = serializers.CharField(source='doctor.specialization', read_only=True)
    created_by_name = serializers.CharField(source='created_by.first_name', read_only=True)
    
    class Meta:
        model = PatientDoctorMapping
        fields = [
            'id', 'patient', 'patient_name', 'doctor', 'doctor_name', 
            'doctor_specialization', 'assigned_date', 'notes', 
            'created_by', 'created_by_name'
        ]
        read_only_fields = ['id', 'assigned_date', 'created_by']
    
    def validate(self, attrs):
        # Check if patient exists and belongs to the user
        patient = attrs.get('patient')
        doctor = attrs.get('doctor')
        request = self.context.get('request')
        
        if request and request.user:
            # Verify patient belongs to the user
            if patient and patient.created_by != request.user:
                raise serializers.ValidationError({"patient": "You don't have permission to assign this patient."})
        
        # Check if mapping already exists (for creation only)
        if self.instance is None:  # Only check during creation
            if PatientDoctorMapping.objects.filter(patient=patient, doctor=doctor).exists():
                raise serializers.ValidationError("This patient is already assigned to this doctor.")
        
        return attrs
