from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def post_loan_applications(db: Session, raw_data: schemas.PostLoanApplications):
    user_id: int = raw_data.user_id
    loan_amount: str = raw_data.loan_amount
    loan_purpose: str = raw_data.loan_purpose
    annual_income: str = raw_data.annual_income
    employment_status: str = raw_data.employment_status
    loan_term_months: int = raw_data.loan_term_months
    application_date: datetime.datetime = raw_data.application_date
    status: str = raw_data.status

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "loan_amount": loan_amount,
        "loan_purpose": loan_purpose,
        "annual_income": annual_income,
        "application_date": application_date,
        "loan_term_months": loan_term_months,
        "employment_status": employment_status,
    }
    new_loan_applications = models.LoanApplications(**record_to_be_added)
    db.add(new_loan_applications)
    db.commit()
    db.refresh(new_loan_applications)
    loan_applications_inserted_record = new_loan_applications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "loan_applications_inserted_record": loan_applications_inserted_record
        },
    }
    return res


async def put_users_user_id(db: Session, raw_data: schemas.PutUsersUserId):
    user_id: int = raw_data.user_id
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    password: str = raw_data.password
    phone: str = raw_data.phone
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "email": email,
            "phone": phone,
            "user_id": user_id,
            "password": password,
            "full_name": full_name,
            "created_at": created_at,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_loan_applications(db: Session):

    query = db.query(models.LoanApplications)

    loan_applications_all = query.all()
    loan_applications_all = (
        [new_data.to_dict() for new_data in loan_applications_all]
        if loan_applications_all
        else loan_applications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_all": loan_applications_all},
    }
    return res


async def get_loan_applications_loan_id(db: Session, loan_id: int):

    query = db.query(models.LoanApplications)
    query = query.filter(and_(models.LoanApplications.loan_id == loan_id))

    loan_applications_one = query.first()

    loan_applications_one = (
        (
            loan_applications_one.to_dict()
            if hasattr(loan_applications_one, "to_dict")
            else vars(loan_applications_one)
        )
        if loan_applications_one
        else loan_applications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_one": loan_applications_one},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_user_id(db: Session, user_id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_loan_applications_loan_id(
    db: Session, raw_data: schemas.PutLoanApplicationsLoanId
):
    loan_id: int = raw_data.loan_id
    user_id: int = raw_data.user_id
    loan_amount: str = raw_data.loan_amount
    loan_purpose: str = raw_data.loan_purpose
    annual_income: str = raw_data.annual_income
    employment_status: str = raw_data.employment_status
    loan_term_months: int = raw_data.loan_term_months
    application_date: datetime.datetime = raw_data.application_date
    status: str = raw_data.status

    query = db.query(models.LoanApplications)
    query = query.filter(and_(models.LoanApplications.loan_id == loan_id))
    loan_applications_edited_record = query.first()

    if loan_applications_edited_record:
        for key, value in {
            "status": status,
            "loan_id": loan_id,
            "user_id": user_id,
            "loan_amount": loan_amount,
            "loan_purpose": loan_purpose,
            "annual_income": annual_income,
            "application_date": application_date,
            "loan_term_months": loan_term_months,
            "employment_status": employment_status,
        }.items():
            setattr(loan_applications_edited_record, key, value)

        db.commit()
        db.refresh(loan_applications_edited_record)

        loan_applications_edited_record = (
            loan_applications_edited_record.to_dict()
            if hasattr(loan_applications_edited_record, "to_dict")
            else vars(loan_applications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_edited_record": loan_applications_edited_record},
    }
    return res


async def delete_loan_applications_loan_id(db: Session, loan_id: int):

    query = db.query(models.LoanApplications)
    query = query.filter(and_(models.LoanApplications.loan_id == loan_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        loan_applications_deleted = record_to_delete.to_dict()
    else:
        loan_applications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_deleted": loan_applications_deleted},
    }
    return res


async def delete_users_user_id(db: Session, user_id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    password: str = raw_data.password
    phone: str = raw_data.phone
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "email": email,
        "phone": phone,
        "password": password,
        "full_name": full_name,
        "created_at": created_at,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def post_login_user(db: Session, raw_data: schemas.PostLoginUser):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(
        and_(models.Users.email == email, models.Users.password == password)
    )

    login_record = query.first()

    login_record = (
        (
            login_record.to_dict()
            if hasattr(login_record, "to_dict")
            else vars(login_record)
        )
        if login_record
        else login_record
    )

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"login_record": login_record},
    }
    return res
