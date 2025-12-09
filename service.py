from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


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


async def post_health_metrics(db: Session, raw_data: schemas.PostHealthMetrics):
    user_id: int = raw_data.user_id
    date: datetime.date = convert_to_datetime(raw_data.date)
    weight: str = raw_data.weight
    blood_pressure: str = raw_data.blood_pressure
    heart_rate: int = raw_data.heart_rate
    calories: int = raw_data.calories

    record_to_be_added = {
        "date": date,
        "weight": weight,
        "user_id": user_id,
        "calories": calories,
        "heart_rate": heart_rate,
        "blood_pressure": blood_pressure,
    }
    new_health_metrics = models.HealthMetrics(**record_to_be_added)
    db.add(new_health_metrics)
    db.commit()
    db.refresh(new_health_metrics)
    health_metrics_inserted_record = new_health_metrics.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"health_metrics_inserted_record": health_metrics_inserted_record},
    }
    return res


async def get_health_metrics(db: Session):

    query = db.query(models.HealthMetrics)

    health_metrics_all = query.all()
    health_metrics_all = (
        [new_data.to_dict() for new_data in health_metrics_all]
        if health_metrics_all
        else health_metrics_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"health_metrics_all": health_metrics_all},
    }
    return res


async def delete_health_metrics_metric_id(db: Session, metric_id: int):

    query = db.query(models.HealthMetrics)
    query = query.filter(and_(models.HealthMetrics.metric_id == metric_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        health_metrics_deleted = record_to_delete.to_dict()
    else:
        health_metrics_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"health_metrics_deleted": health_metrics_deleted},
    }
    return res


async def get_water_tracking(db: Session):

    query = db.query(models.WaterTracking)

    water_tracking_all = query.all()
    water_tracking_all = (
        [new_data.to_dict() for new_data in water_tracking_all]
        if water_tracking_all
        else water_tracking_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"water_tracking_all": water_tracking_all},
    }
    return res


async def put_water_tracking_water_id(
    db: Session, raw_data: schemas.PutWaterTrackingWaterId
):
    water_id: int = raw_data.water_id
    user_id: int = raw_data.user_id
    date: datetime.date = convert_to_datetime(raw_data.date)
    glasses: int = raw_data.glasses

    query = db.query(models.WaterTracking)
    query = query.filter(and_(models.WaterTracking.water_id == water_id))
    water_tracking_edited_record = query.first()

    if water_tracking_edited_record:
        for key, value in {
            "date": date,
            "glasses": glasses,
            "user_id": user_id,
            "water_id": water_id,
        }.items():
            setattr(water_tracking_edited_record, key, value)

        db.commit()
        db.refresh(water_tracking_edited_record)

        water_tracking_edited_record = (
            water_tracking_edited_record.to_dict()
            if hasattr(water_tracking_edited_record, "to_dict")
            else vars(water_tracking_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"water_tracking_edited_record": water_tracking_edited_record},
    }
    return res


async def delete_water_tracking_water_id(db: Session, water_id: int):

    query = db.query(models.WaterTracking)
    query = query.filter(and_(models.WaterTracking.water_id == water_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        water_tracking_deleted = record_to_delete.to_dict()
    else:
        water_tracking_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"water_tracking_deleted": water_tracking_deleted},
    }
    return res


async def get_activities_activity_id(db: Session, activity_id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.activity_id == activity_id))

    activities_one = query.first()

    activities_one = (
        (
            activities_one.to_dict()
            if hasattr(activities_one, "to_dict")
            else vars(activities_one)
        )
        if activities_one
        else activities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_one": activities_one},
    }
    return res


async def post_sleep_tracking(db: Session, raw_data: schemas.PostSleepTracking):
    user_id: int = raw_data.user_id
    sleep_hours: str = raw_data.sleep_hours
    sleep_date: datetime.date = convert_to_datetime(raw_data.sleep_date)

    record_to_be_added = {
        "user_id": user_id,
        "sleep_date": sleep_date,
        "sleep_hours": sleep_hours,
    }
    new_sleep_tracking = models.SleepTracking(**record_to_be_added)
    db.add(new_sleep_tracking)
    db.commit()
    db.refresh(new_sleep_tracking)
    sleep_tracking_inserted_record = new_sleep_tracking.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sleep_tracking_inserted_record": sleep_tracking_inserted_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "email": email,
        "full_name": full_name,
        "created_at": created_at,
        "password_hash": password_hash,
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


async def get_activities(db: Session):

    query = db.query(models.Activities)

    activities_all = query.all()
    activities_all = (
        [new_data.to_dict() for new_data in activities_all]
        if activities_all
        else activities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_all": activities_all},
    }
    return res


async def get_water_tracking_water_id(db: Session, water_id: int):

    query = db.query(models.WaterTracking)
    query = query.filter(and_(models.WaterTracking.water_id == water_id))

    water_tracking_one = query.first()

    water_tracking_one = (
        (
            water_tracking_one.to_dict()
            if hasattr(water_tracking_one, "to_dict")
            else vars(water_tracking_one)
        )
        if water_tracking_one
        else water_tracking_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"water_tracking_one": water_tracking_one},
    }
    return res


async def put_activities_activity_id(
    db: Session, raw_data: schemas.PutActivitiesActivityId
):
    activity_id: int = raw_data.activity_id
    user_id: int = raw_data.user_id
    activity_type: str = raw_data.activity_type
    duration_minutes: int = raw_data.duration_minutes
    calories_burned: int = raw_data.calories_burned
    activity_date: datetime.date = convert_to_datetime(raw_data.activity_date)

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.activity_id == activity_id))
    activities_edited_record = query.first()

    if activities_edited_record:
        for key, value in {
            "user_id": user_id,
            "activity_id": activity_id,
            "activity_date": activity_date,
            "activity_type": activity_type,
            "calories_burned": calories_burned,
            "duration_minutes": duration_minutes,
        }.items():
            setattr(activities_edited_record, key, value)

        db.commit()
        db.refresh(activities_edited_record)

        activities_edited_record = (
            activities_edited_record.to_dict()
            if hasattr(activities_edited_record, "to_dict")
            else vars(activities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_edited_record": activities_edited_record},
    }
    return res


async def delete_activities_activity_id(db: Session, activity_id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.activity_id == activity_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        activities_deleted = record_to_delete.to_dict()
    else:
        activities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_deleted": activities_deleted},
    }
    return res


async def get_sleep_tracking(db: Session):

    query = db.query(models.SleepTracking)

    sleep_tracking_all = query.all()
    sleep_tracking_all = (
        [new_data.to_dict() for new_data in sleep_tracking_all]
        if sleep_tracking_all
        else sleep_tracking_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sleep_tracking_all": sleep_tracking_all},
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


async def put_sleep_tracking_sleep_id(
    db: Session, raw_data: schemas.PutSleepTrackingSleepId
):
    sleep_id: int = raw_data.sleep_id
    user_id: int = raw_data.user_id
    sleep_hours: str = raw_data.sleep_hours
    sleep_date: datetime.date = convert_to_datetime(raw_data.sleep_date)

    query = db.query(models.SleepTracking)
    query = query.filter(and_(models.SleepTracking.sleep_id == sleep_id))
    sleep_tracking_edited_record = query.first()

    if sleep_tracking_edited_record:
        for key, value in {
            "user_id": user_id,
            "sleep_id": sleep_id,
            "sleep_date": sleep_date,
            "sleep_hours": sleep_hours,
        }.items():
            setattr(sleep_tracking_edited_record, key, value)

        db.commit()
        db.refresh(sleep_tracking_edited_record)

        sleep_tracking_edited_record = (
            sleep_tracking_edited_record.to_dict()
            if hasattr(sleep_tracking_edited_record, "to_dict")
            else vars(sleep_tracking_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sleep_tracking_edited_record": sleep_tracking_edited_record},
    }
    return res


async def delete_sleep_tracking_sleep_id(db: Session, sleep_id: int):

    query = db.query(models.SleepTracking)
    query = query.filter(and_(models.SleepTracking.sleep_id == sleep_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        sleep_tracking_deleted = record_to_delete.to_dict()
    else:
        sleep_tracking_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sleep_tracking_deleted": sleep_tracking_deleted},
    }
    return res


async def get_health_metrics_metric_id(db: Session, metric_id: int):

    query = db.query(models.HealthMetrics)
    query = query.filter(and_(models.HealthMetrics.metric_id == metric_id))

    health_metrics_one = query.first()

    health_metrics_one = (
        (
            health_metrics_one.to_dict()
            if hasattr(health_metrics_one, "to_dict")
            else vars(health_metrics_one)
        )
        if health_metrics_one
        else health_metrics_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"health_metrics_one": health_metrics_one},
    }
    return res


async def get_sleep_tracking_sleep_id(db: Session, sleep_id: int):

    query = db.query(models.SleepTracking)
    query = query.filter(and_(models.SleepTracking.sleep_id == sleep_id))

    sleep_tracking_one = query.first()

    sleep_tracking_one = (
        (
            sleep_tracking_one.to_dict()
            if hasattr(sleep_tracking_one, "to_dict")
            else vars(sleep_tracking_one)
        )
        if sleep_tracking_one
        else sleep_tracking_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sleep_tracking_one": sleep_tracking_one},
    }
    return res


async def post_activities(db: Session, raw_data: schemas.PostActivities):
    user_id: int = raw_data.user_id
    activity_type: str = raw_data.activity_type
    duration_minutes: int = raw_data.duration_minutes
    calories_burned: int = raw_data.calories_burned
    activity_date: datetime.date = convert_to_datetime(raw_data.activity_date)

    record_to_be_added = {
        "user_id": user_id,
        "activity_date": activity_date,
        "activity_type": activity_type,
        "calories_burned": calories_burned,
        "duration_minutes": duration_minutes,
    }
    new_activities = models.Activities(**record_to_be_added)
    db.add(new_activities)
    db.commit()
    db.refresh(new_activities)
    activities_inserted_record = new_activities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_inserted_record": activities_inserted_record},
    }
    return res


async def post_water_tracking(db: Session, raw_data: schemas.PostWaterTracking):
    user_id: int = raw_data.user_id
    date: datetime.date = convert_to_datetime(raw_data.date)
    glasses: int = raw_data.glasses

    record_to_be_added = {"date": date, "glasses": glasses, "user_id": user_id}
    new_water_tracking = models.WaterTracking(**record_to_be_added)
    db.add(new_water_tracking)
    db.commit()
    db.refresh(new_water_tracking)
    water_tracking_inserted_record = new_water_tracking.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"water_tracking_inserted_record": water_tracking_inserted_record},
    }
    return res


async def put_health_metrics_metric_id(
    db: Session, raw_data: schemas.PutHealthMetricsMetricId
):
    metric_id: int = raw_data.metric_id
    user_id: int = raw_data.user_id
    date: datetime.date = convert_to_datetime(raw_data.date)
    weight: str = raw_data.weight
    blood_pressure: str = raw_data.blood_pressure
    heart_rate: int = raw_data.heart_rate
    calories: int = raw_data.calories

    query = db.query(models.HealthMetrics)
    query = query.filter(and_(models.HealthMetrics.metric_id == metric_id))
    health_metrics_edited_record = query.first()

    if health_metrics_edited_record:
        for key, value in {
            "date": date,
            "weight": weight,
            "user_id": user_id,
            "calories": calories,
            "metric_id": metric_id,
            "heart_rate": heart_rate,
            "blood_pressure": blood_pressure,
        }.items():
            setattr(health_metrics_edited_record, key, value)

        db.commit()
        db.refresh(health_metrics_edited_record)

        health_metrics_edited_record = (
            health_metrics_edited_record.to_dict()
            if hasattr(health_metrics_edited_record, "to_dict")
            else vars(health_metrics_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"health_metrics_edited_record": health_metrics_edited_record},
    }
    return res


async def put_users_user_id(db: Session, raw_data: schemas.PutUsersUserId):
    user_id: int = raw_data.user_id
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "email": email,
            "user_id": user_id,
            "full_name": full_name,
            "created_at": created_at,
            "password_hash": password_hash,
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
