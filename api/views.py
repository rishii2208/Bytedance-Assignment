from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from .models import Patient, Doctor, PatientDoctorMapping
from .serializers import (
    UserRegistrationSerializer, 
    UserLoginSerializer,
    PatientSerializer, 
    DoctorSerializer, 
    PatientDoctorMappingSerializer
)


# Authentication Views
@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    """
    Register a new user
    POST /api/auth/register/
    """
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        
        # Generate JWT tokens
        refresh = RefreshToken.for_user(user)
        
        return Response({
            'message': 'User registered successfully',
            'user': {
                'id': user.id,
                'name': user.first_name,
                'email': user.email,
            },
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        }, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def login_user(request):
    """
    Login user and return JWT token
    POST /api/auth/login/
    """
    serializer = UserLoginSerializer(data=request.data)
    if serializer.is_valid():
        email = serializer.validated_data['email']
        password = serializer.validated_data['password']
        
        # Authenticate user
        try:
            user = User.objects.get(email=email)
            user = authenticate(username=user.username, password=password)
        except User.DoesNotExist:
            user = None
        
        if user is not None:
            # Generate JWT tokens
            refresh = RefreshToken.for_user(user)
            
            return Response({
                'message': 'Login successful',
                'user': {
                    'id': user.id,
                    'name': user.first_name,
                    'email': user.email,
                },
                'tokens': {
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                }
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                'error': 'Invalid credentials'
            }, status=status.HTTP_401_UNAUTHORIZED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Patient ViewSet
class PatientViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Patient CRUD operations
    """
    serializer_class = PatientSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """Return patients created by the authenticated user only"""
        return Patient.objects.filter(created_by=self.request.user)
    
    def perform_create(self, serializer):
        """Set the created_by field to the current user"""
        serializer.save(created_by=self.request.user)
    
    def create(self, request, *args, **kwargs):
        """Create a new patient"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        return Response({
            'message': 'Patient created successfully',
            'patient': serializer.data
        }, status=status.HTTP_201_CREATED)
    
    def update(self, request, *args, **kwargs):
        """Update a patient"""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        
        return Response({
            'message': 'Patient updated successfully',
            'patient': serializer.data
        })
    
    def destroy(self, request, *args, **kwargs):
        """Delete a patient"""
        instance = self.get_object()
        self.perform_destroy(instance)
        
        return Response({
            'message': 'Patient deleted successfully'
        }, status=status.HTTP_200_OK)


# Doctor ViewSet
class DoctorViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Doctor CRUD operations
    """
    serializer_class = DoctorSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """Return all doctors (accessible to all authenticated users)"""
        return Doctor.objects.all()
    
    def perform_create(self, serializer):
        """Set the created_by field to the current user"""
        serializer.save(created_by=self.request.user)
    
    def create(self, request, *args, **kwargs):
        """Create a new doctor"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        return Response({
            'message': 'Doctor created successfully',
            'doctor': serializer.data
        }, status=status.HTTP_201_CREATED)
    
    def update(self, request, *args, **kwargs):
        """Update a doctor"""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        
        return Response({
            'message': 'Doctor updated successfully',
            'doctor': serializer.data
        })
    
    def destroy(self, request, *args, **kwargs):
        """Delete a doctor"""
        instance = self.get_object()
        self.perform_destroy(instance)
        
        return Response({
            'message': 'Doctor deleted successfully'
        }, status=status.HTTP_200_OK)


# Patient-Doctor Mapping ViewSet
class PatientDoctorMappingViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Patient-Doctor mapping operations
    """
    serializer_class = PatientDoctorMappingSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """Return mappings created by the authenticated user"""
        patient_id = self.request.query_params.get('patient_id', None)
        
        queryset = PatientDoctorMapping.objects.filter(created_by=self.request.user)
        
        # Filter by patient_id if provided
        if patient_id:
            queryset = queryset.filter(patient_id=patient_id)
        
        return queryset
    
    def perform_create(self, serializer):
        """Set the created_by field to the current user"""
        serializer.save(created_by=self.request.user)
    
    def create(self, request, *args, **kwargs):
        """Create a new patient-doctor mapping"""
        serializer = self.get_serializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        return Response({
            'message': 'Doctor assigned to patient successfully',
            'mapping': serializer.data
        }, status=status.HTTP_201_CREATED)
    
    def destroy(self, request, *args, **kwargs):
        """Remove a patient-doctor mapping"""
        instance = self.get_object()
        self.perform_destroy(instance)
        
        return Response({
            'message': 'Doctor removed from patient successfully'
        }, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'], url_path='patient/(?P<patient_id>[0-9]+)')
    def get_by_patient(self, request, patient_id=None):
        """
        Get all doctors assigned to a specific patient
        GET /api/mappings/patient/<patient_id>/
        """
        try:
            patient = Patient.objects.get(id=patient_id, created_by=request.user)
        except Patient.DoesNotExist:
            return Response({
                'error': 'Patient not found or you do not have permission to access this patient'
            }, status=status.HTTP_404_NOT_FOUND)
        
        mappings = PatientDoctorMapping.objects.filter(patient=patient, created_by=request.user)
        serializer = self.get_serializer(mappings, many=True)
        
        return Response({
            'patient': {
                'id': patient.id,
                'name': patient.name
            },
            'doctors': serializer.data
        })
