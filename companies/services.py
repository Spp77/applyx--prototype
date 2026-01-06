from django.db import IntegrityError, transaction
from django.core.exceptions import ObjectDoesNotExist
from .models import Company
from .exceptions import (
    CompanyNotFound, CompanyCreateError, CompanyUpdateError, CompanyDeleteError
)

def list_companies(active_only=True):
    qs = Company.objects.all()
    if active_only:
        qs = qs.filter(is_active=True)
    return qs

def get_company_or_error(company_id):
    try:
        return Company.objects.get(id=company_id)
    except ObjectDoesNotExist:
        raise CompanyNotFound(f"Company with id={company_id} not found.")

def create_company(data, owner=None):
    try:
        with transaction.atomic():
            obj = Company.objects.create(owner=owner, **data)
            return obj
    except IntegrityError as exc:
        raise CompanyCreateError(f"Failed to create company: {str(exc)}")

def update_company(company_id, data):
    try:
        company = get_company_or_error(company_id)
        for k, v in data.items():
            setattr(company, k, v)
        company.save()
        return company
    except CompanyNotFound:
        raise
    except Exception as exc:
        raise CompanyUpdateError(f"Failed to update company: {str(exc)}")

def delete_company(company_id):
    try:
        company = get_company_or_error(company_id)
        company.is_active = False
        company.save()
        return company
    except CompanyNotFound:
        raise
    except Exception as exc:
        raise CompanyDeleteError(f"Failed to delete company: {str(exc)}")
