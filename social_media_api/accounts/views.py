# accounts/views.py
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework.views import APIView
from django.contrib.auth import authenticate

from .models import CustomUser
from .serializers import RegistrationSerializer, CustomUserSerializer, LoginSerializer


class RegistrationView(generics.CreateAPIView):
    """Handle user registration."""
    queryset = CustomUser.objects.all()
    serializer_class = RegistrationSerializer
    permission_classes = (permissions.AllowAny,)

    def perform_create(self, serializer):
        user = serializer.save()
        # Automatically create and return a token upon successful registration
        token, created = Token.objects.get_or_create(user=user)
        self.headers = self.get_success_headers(serializer.data)
        self.token = token.key

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        # Include the token in the response
        response_data = serializer.data
        response_data['token'] = self.token
        
        return Response(response_data, status=status.HTTP_201_CREATED, headers=self.headers)


class LoginView(APIView):
    """Handle user login and token retrieval."""
    permission_classes = (permissions.AllowAny,)
    serializer_class = LoginSerializer # For swagger documentation

    def post(self, request, *args, **kwargs):
        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            token, created = Token.objects.get_or_create(user=user)
            return Response({"token": token.key, "username": user.username})
        else:
            return Response({"error": "Invalid Credentials"}, status=status.HTTP_400_BAD_REQUEST)


class ProfileManagementView(generics.RetrieveUpdateAPIView):
    """View to retrieve or update the authenticated user's profile."""
    serializer_class = CustomUserSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_object(self):
        # The object to retrieve/update is the currently authenticated user
        return self.request.user