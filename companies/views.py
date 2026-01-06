from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import CompanySerializer
from . import services
from .exceptions import (
    CompanyNotFound, CompanyCreateError, CompanyUpdateError, CompanyDeleteError
)

class CompanyListCreateAPIView(APIView):
    def get(self, request):
        qs = services.list_companies(active_only=True)
        serializer = CompanySerializer(qs, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CompanySerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        try:
            company = services.create_company(serializer.validated_data, owner=None)
            out = CompanySerializer(company)
            return Response(out.data, status=status.HTTP_201_CREATED)
        except CompanyCreateError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception:
            return Response({"detail": "Unexpected error"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class CompanyDetailAPIView(APIView):
    def get(self, request, company_id):
        try:
            company = services.get_company_or_error(company_id)
            serializer = CompanySerializer(company)
            return Response(serializer.data)
        except CompanyNotFound as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, company_id):
        serializer = CompanySerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        try:
            company = services.update_company(company_id, serializer.validated_data)
            return Response(CompanySerializer(company).data)
        except CompanyNotFound as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_404_NOT_FOUND)
        except CompanyUpdateError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, company_id):
        try:
            company = services.get_company_or_error(company_id)
        except CompanyNotFound as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_404_NOT_FOUND)

        serializer = CompanySerializer(company, data=request.data, partial=True)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        try:
            company = services.update_company(company_id, serializer.validated_data)
            return Response(CompanySerializer(company).data)
        except CompanyUpdateError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, company_id):
        try:
            services.delete_company(company_id)
            return Response({"detail": "Company deactivated"}, status=status.HTTP_200_OK)
        except CompanyNotFound as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_404_NOT_FOUND)
        except CompanyDeleteError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
