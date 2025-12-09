from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Activities(BaseModel):
    user_id: int
    activity_type: Optional[str]=None
    duration_minutes: Optional[int]=None
    calories_burned: Optional[int]=None
    activity_date: Optional[datetime.date]=None


class ReadActivities(BaseModel):
    user_id: int
    activity_type: Optional[str]=None
    duration_minutes: Optional[int]=None
    calories_burned: Optional[int]=None
    activity_date: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    full_name: str
    email: str
    password_hash: str
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    full_name: str
    email: str
    password_hash: str
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class HealthMetrics(BaseModel):
    user_id: int
    date: datetime.date
    weight: Optional[Any]=None
    blood_pressure: Optional[str]=None
    heart_rate: Optional[int]=None
    calories: Optional[int]=None


class ReadHealthMetrics(BaseModel):
    user_id: int
    date: datetime.date
    weight: Optional[Any]=None
    blood_pressure: Optional[str]=None
    heart_rate: Optional[int]=None
    calories: Optional[int]=None
    class Config:
        from_attributes = True


class SleepTracking(BaseModel):
    user_id: int
    sleep_hours: Optional[Any]=None
    sleep_date: Optional[datetime.date]=None


class ReadSleepTracking(BaseModel):
    user_id: int
    sleep_hours: Optional[Any]=None
    sleep_date: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class WaterTracking(BaseModel):
    user_id: int
    date: datetime.date
    glasses: Optional[int]=None


class ReadWaterTracking(BaseModel):
    user_id: int
    date: datetime.date
    glasses: Optional[int]=None
    class Config:
        from_attributes = True




class PostHealthMetrics(BaseModel):
    user_id: int = Field(...)
    date: Any = Field(...)
    weight: Optional[str]=None
    blood_pressure: Optional[str]=None
    heart_rate: Optional[int]=None
    calories: Optional[int]=None

    class Config:
        from_attributes = True



class PutWaterTrackingWaterId(BaseModel):
    water_id: int = Field(...)
    user_id: int = Field(...)
    date: Any = Field(...)
    glasses: Optional[int]=None

    class Config:
        from_attributes = True



class PostSleepTracking(BaseModel):
    user_id: int = Field(...)
    sleep_hours: Optional[str]=None
    sleep_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    full_name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password_hash: str = Field(..., max_length=255)
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutActivitiesActivityId(BaseModel):
    activity_id: int = Field(...)
    user_id: int = Field(...)
    activity_type: Optional[str]=None
    duration_minutes: Optional[int]=None
    calories_burned: Optional[int]=None
    activity_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PutSleepTrackingSleepId(BaseModel):
    sleep_id: int = Field(...)
    user_id: int = Field(...)
    sleep_hours: Optional[str]=None
    sleep_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PostActivities(BaseModel):
    user_id: int = Field(...)
    activity_type: Optional[str]=None
    duration_minutes: Optional[int]=None
    calories_burned: Optional[int]=None
    activity_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PostWaterTracking(BaseModel):
    user_id: int = Field(...)
    date: Any = Field(...)
    glasses: Optional[int]=None

    class Config:
        from_attributes = True



class PutHealthMetricsMetricId(BaseModel):
    metric_id: int = Field(...)
    user_id: int = Field(...)
    date: Any = Field(...)
    weight: Optional[str]=None
    blood_pressure: Optional[str]=None
    heart_rate: Optional[int]=None
    calories: Optional[int]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: int = Field(...)
    full_name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password_hash: str = Field(..., max_length=255)
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteHealthMetricsMetricIdQueryParams(BaseModel):
    """Query parameter validation for delete_health_metrics_metric_id"""
    metric_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteWaterTrackingWaterIdQueryParams(BaseModel):
    """Query parameter validation for delete_water_tracking_water_id"""
    water_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetActivitiesActivityIdQueryParams(BaseModel):
    """Query parameter validation for get_activities_activity_id"""
    activity_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetWaterTrackingWaterIdQueryParams(BaseModel):
    """Query parameter validation for get_water_tracking_water_id"""
    water_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteActivitiesActivityIdQueryParams(BaseModel):
    """Query parameter validation for delete_activities_activity_id"""
    activity_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteSleepTrackingSleepIdQueryParams(BaseModel):
    """Query parameter validation for delete_sleep_tracking_sleep_id"""
    sleep_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetHealthMetricsMetricIdQueryParams(BaseModel):
    """Query parameter validation for get_health_metrics_metric_id"""
    metric_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetSleepTrackingSleepIdQueryParams(BaseModel):
    """Query parameter validation for get_sleep_tracking_sleep_id"""
    sleep_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True
