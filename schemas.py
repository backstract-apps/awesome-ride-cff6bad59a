from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Bins(BaseModel):
    bin_token: str
    request_count: int
    last_activity_at_dt: Optional[Any]=None
    created_at_dt: Any


class ReadBins(BaseModel):
    bin_token: str
    request_count: int
    last_activity_at_dt: Optional[Any]=None
    created_at_dt: Any
    class Config:
        from_attributes = True


class CapturedRequests(BaseModel):
    bin_id: int
    method: str
    path: str
    headers: Optional[str]=None
    query_params: Optional[str]=None
    body_raw: Optional[str]=None
    body_content_type: Optional[str]=None
    client_ip: Optional[str]=None
    captured_at_dt: Any


class ReadCapturedRequests(BaseModel):
    bin_id: int
    method: str
    path: str
    headers: Optional[str]=None
    query_params: Optional[str]=None
    body_raw: Optional[str]=None
    body_content_type: Optional[str]=None
    client_ip: Optional[str]=None
    captured_at_dt: Any
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCapturedRequestsId(BaseModel):
    id: str = Field(..., max_length=100)
    bin_id: Union[int, float] = Field(...)
    method: str = Field(..., max_length=16)
    path: str = Field(..., max_length=100)
    headers: Optional[str]=None
    query_params: Optional[str]=None
    body_raw: Optional[str]=None
    body_content_type: Optional[str]=None
    client_ip: Optional[str]=None
    captured_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostBins(BaseModel):
    bin_token: str = Field(..., max_length=64)
    request_count: Union[int, float] = Field(...)
    last_activity_at_dt: Optional[str]=None
    created_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutBinsId(BaseModel):
    id: str = Field(..., max_length=100)
    bin_token: str = Field(..., max_length=64)
    request_count: Union[int, float] = Field(...)
    last_activity_at_dt: Optional[str]=None
    created_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostCapturedRequests(BaseModel):
    bin_id: int = Field(...)
    method: str = Field(..., max_length=16)
    path: str = Field(..., max_length=100)
    headers: Optional[str]=None
    query_params: Optional[str]=None
    body_raw: Optional[str]=None
    body_content_type: Optional[str]=None
    client_ip: Optional[str]=None
    captured_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCapturedRequestsIdQueryParams(BaseModel):
    """Query parameter validation for get_captured_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCapturedRequestsIdQueryParams(BaseModel):
    """Query parameter validation for delete_captured_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBinsIdQueryParams(BaseModel):
    """Query parameter validation for get_bins_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBinsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bins_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
