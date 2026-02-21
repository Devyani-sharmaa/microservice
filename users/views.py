from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.hashers import make_password, check_password
from pymongo import MongoClient
from bson import ObjectId
from datetime import datetime

# MongoDB connection
client = MongoClient("mongodb://admin:admin123@localhost:27017/")
db = client["testdb"]
collection = db["users"]


# =========================
# REGISTER API
# =========================
class RegisterView(APIView):

    def post(self, request):
        name = request.data.get("name")
        email = request.data.get("email")
        password = request.data.get("password")

        if not name or not email or not password:
            return Response(
                {"error": "All fields are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if collection.find_one({"email": email}):
            return Response(
                {"error": "User already exists"},
                status=status.HTTP_400_BAD_REQUEST
            )

        user_data = {
            "name": name,
            "email": email,
            "password": make_password(password),
            "created_at": datetime.utcnow()
        }

        collection.insert_one(user_data)

        return Response(
            {"message": "User registered successfully"},
            status=status.HTTP_201_CREATED
        )


# =========================
# LOGIN API
# =========================
class LoginView(APIView):

    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        user = collection.find_one({"email": email})

        if not user or not check_password(password, user["password"]):
            return Response(
                {"error": "Invalid credentials"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        # Create dummy Django user object for JWT
        from django.contrib.auth.models import User

        django_user, created = User.objects.get_or_create(
            username=email,
            defaults={"email": email}
        )

        refresh = RefreshToken.for_user(django_user)

        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh)
        })
# =========================
# PROFILE API (JWT Required)
# =========================
class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user   # THIS IS DJANGO USER

        return Response({
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "is_staff": user.is_staff
        })

# =========================
# TEST API
# =========================
class TestAPI(APIView):

    def get(self, request):
        return Response({"message": "User Service running successfully 🚀"})