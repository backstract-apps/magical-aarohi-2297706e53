from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    full_name: str
    email: str
    password: str
    phone: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    full_name: str
    email: str
    password: str
    phone: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class LoanApplications(BaseModel):
    user_id: Optional[int]=None
    loan_amount: Any
    loan_purpose: str
    annual_income: Any
    employment_status: Optional[str]=None
    loan_term_months: int
    application_date: Optional[datetime.time]=None
    status: Optional[str]=None


class ReadLoanApplications(BaseModel):
    user_id: Optional[int]=None
    loan_amount: Any
    loan_purpose: str
    annual_income: Any
    employment_status: Optional[str]=None
    loan_term_months: int
    application_date: Optional[datetime.time]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True




class PostLoanApplications(BaseModel):
    user_id: Optional[int]=None
    loan_amount: Optional[str]=None
    loan_purpose: Optional[str]=None
    annual_income: Optional[str]=None
    employment_status: Optional[str]=None
    loan_term_months: Optional[int]=None
    application_date: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: Optional[int]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutLoanApplicationsLoanId(BaseModel):
    loan_id: Optional[int]=None
    user_id: Optional[int]=None
    loan_amount: Optional[str]=None
    loan_purpose: Optional[str]=None
    annual_income: Optional[str]=None
    employment_status: Optional[str]=None
    loan_term_months: Optional[int]=None
    application_date: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    full_name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLoginUser(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True

