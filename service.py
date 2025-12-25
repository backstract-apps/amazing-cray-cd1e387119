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
        return datetime.now()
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


async def get_tasks(db: Session):

    query = db.query(models.Tasks)

    tasks_all = query.all()
    tasks_all = (
        [new_data.to_dict() for new_data in tasks_all] if tasks_all else tasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_all": tasks_all},
    }
    return res


async def get_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    tasks_one = query.first()

    tasks_one = (
        (tasks_one.to_dict() if hasattr(tasks_one, "to_dict") else vars(tasks_one))
        if tasks_one
        else tasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_one": tasks_one},
    }
    return res


async def get_audio_tracks_id(db: Session, id: int):

    query = db.query(models.AudioTracks)
    query = query.filter(and_(models.AudioTracks.id == id))

    audio_tracks_one = query.first()

    audio_tracks_one = (
        (
            audio_tracks_one.to_dict()
            if hasattr(audio_tracks_one, "to_dict")
            else vars(audio_tracks_one)
        )
        if audio_tracks_one
        else audio_tracks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audio_tracks_one": audio_tracks_one},
    }
    return res


async def put_audio_tracks_id(db: Session, raw_data: schemas.PutAudioTracksId):
    id: int = raw_data.id
    title: str = raw_data.title
    file_url: str = raw_data.file_url
    is_default: int = raw_data.is_default
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AudioTracks)
    query = query.filter(and_(models.AudioTracks.id == id))
    audio_tracks_edited_record = query.first()

    if audio_tracks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "file_url": file_url,
            "is_default": is_default,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(audio_tracks_edited_record, key, value)

        db.commit()

        # db.refresh(audio_tracks_edited_record)

        audio_tracks_edited_record = (
            audio_tracks_edited_record.to_dict()
            if hasattr(audio_tracks_edited_record, "to_dict")
            else vars(audio_tracks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audio_tracks_edited_record": audio_tracks_edited_record},
    }
    return res


async def get_focus_sessions_id(db: Session, id: int):

    query = db.query(models.FocusSessions)
    query = query.filter(and_(models.FocusSessions.id == id))

    focus_sessions_one = query.first()

    focus_sessions_one = (
        (
            focus_sessions_one.to_dict()
            if hasattr(focus_sessions_one, "to_dict")
            else vars(focus_sessions_one)
        )
        if focus_sessions_one
        else focus_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"focus_sessions_one": focus_sessions_one},
    }
    return res


async def post_backgrounds(db: Session, raw_data: schemas.PostBackgrounds):
    name: str = raw_data.name
    image_url: str = raw_data.image_url
    is_default: int = raw_data.is_default
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "image_url": image_url,
        "is_default": is_default,
        "created_at_dt": created_at_dt,
    }
    new_backgrounds = models.Backgrounds(**record_to_be_added)
    db.add(new_backgrounds)
    db.commit()
    # db.refresh(new_backgrounds)
    backgrounds_inserted_record = new_backgrounds.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"backgrounds_inserted_record": backgrounds_inserted_record},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    current_background_id: int = raw_data.current_background_id
    current_audio_track_id: int = raw_data.current_audio_track_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
        "current_background_id": current_background_id,
        "current_audio_track_id": current_audio_track_id,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    current_background_id: int = raw_data.current_background_id
    current_audio_track_id: int = raw_data.current_audio_track_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
            "current_background_id": current_background_id,
            "current_audio_track_id": current_audio_track_id,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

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


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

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


async def put_focus_sessions_id(db: Session, raw_data: schemas.PutFocusSessionsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    task_id: int = raw_data.task_id
    duration_minutes: int = raw_data.duration_minutes
    session_type: str = raw_data.session_type
    completed_at_dt: str = convert_to_datetime(raw_data.completed_at_dt)

    query = db.query(models.FocusSessions)
    query = query.filter(and_(models.FocusSessions.id == id))
    focus_sessions_edited_record = query.first()

    if focus_sessions_edited_record:
        for key, value in {
            "id": id,
            "task_id": task_id,
            "user_id": user_id,
            "session_type": session_type,
            "completed_at_dt": completed_at_dt,
            "duration_minutes": duration_minutes,
        }.items():
            setattr(focus_sessions_edited_record, key, value)

        db.commit()

        # db.refresh(focus_sessions_edited_record)

        focus_sessions_edited_record = (
            focus_sessions_edited_record.to_dict()
            if hasattr(focus_sessions_edited_record, "to_dict")
            else vars(focus_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"focus_sessions_edited_record": focus_sessions_edited_record},
    }
    return res


async def get_focus_sessions(db: Session):

    query = db.query(models.FocusSessions)

    focus_sessions_all = query.all()
    focus_sessions_all = (
        [new_data.to_dict() for new_data in focus_sessions_all]
        if focus_sessions_all
        else focus_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"focus_sessions_all": focus_sessions_all},
    }
    return res


async def post_focus_sessions(db: Session, raw_data: schemas.PostFocusSessions):
    user_id: int = raw_data.user_id
    task_id: int = raw_data.task_id
    duration_minutes: int = raw_data.duration_minutes
    session_type: str = raw_data.session_type
    completed_at_dt: str = convert_to_datetime(raw_data.completed_at_dt)

    record_to_be_added = {
        "task_id": task_id,
        "user_id": user_id,
        "session_type": session_type,
        "completed_at_dt": completed_at_dt,
        "duration_minutes": duration_minutes,
    }
    new_focus_sessions = models.FocusSessions(**record_to_be_added)
    db.add(new_focus_sessions)
    db.commit()
    # db.refresh(new_focus_sessions)
    focus_sessions_inserted_record = new_focus_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"focus_sessions_inserted_record": focus_sessions_inserted_record},
    }
    return res


async def put_backgrounds_id(db: Session, raw_data: schemas.PutBackgroundsId):
    id: int = raw_data.id
    name: str = raw_data.name
    image_url: str = raw_data.image_url
    is_default: int = raw_data.is_default
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Backgrounds)
    query = query.filter(and_(models.Backgrounds.id == id))
    backgrounds_edited_record = query.first()

    if backgrounds_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "image_url": image_url,
            "is_default": is_default,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(backgrounds_edited_record, key, value)

        db.commit()

        # db.refresh(backgrounds_edited_record)

        backgrounds_edited_record = (
            backgrounds_edited_record.to_dict()
            if hasattr(backgrounds_edited_record, "to_dict")
            else vars(backgrounds_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"backgrounds_edited_record": backgrounds_edited_record},
    }
    return res


async def delete_audio_tracks_id(db: Session, id: int):

    query = db.query(models.AudioTracks)
    query = query.filter(and_(models.AudioTracks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        audio_tracks_deleted = record_to_delete.to_dict()
    else:
        audio_tracks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audio_tracks_deleted": audio_tracks_deleted},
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


async def delete_focus_sessions_id(db: Session, id: int):

    query = db.query(models.FocusSessions)
    query = query.filter(and_(models.FocusSessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        focus_sessions_deleted = record_to_delete.to_dict()
    else:
        focus_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"focus_sessions_deleted": focus_sessions_deleted},
    }
    return res


async def get_audio_tracks(db: Session):

    query = db.query(models.AudioTracks)

    audio_tracks_all = query.all()
    audio_tracks_all = (
        [new_data.to_dict() for new_data in audio_tracks_all]
        if audio_tracks_all
        else audio_tracks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audio_tracks_all": audio_tracks_all},
    }
    return res


async def delete_backgrounds_id(db: Session, id: int):

    query = db.query(models.Backgrounds)
    query = query.filter(and_(models.Backgrounds.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        backgrounds_deleted = record_to_delete.to_dict()
    else:
        backgrounds_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"backgrounds_deleted": backgrounds_deleted},
    }
    return res


async def get_backgrounds_id(db: Session, id: int):

    query = db.query(models.Backgrounds)
    query = query.filter(and_(models.Backgrounds.id == id))

    backgrounds_one = query.first()

    backgrounds_one = (
        (
            backgrounds_one.to_dict()
            if hasattr(backgrounds_one, "to_dict")
            else vars(backgrounds_one)
        )
        if backgrounds_one
        else backgrounds_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"backgrounds_one": backgrounds_one},
    }
    return res


async def post_tasks(db: Session, raw_data: schemas.PostTasks):
    user_id: int = raw_data.user_id
    title: str = raw_data.title
    priority: int = raw_data.priority
    is_completed: int = raw_data.is_completed
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "user_id": user_id,
        "priority": priority,
        "is_completed": is_completed,
        "created_at_dt": created_at_dt,
    }
    new_tasks = models.Tasks(**record_to_be_added)
    db.add(new_tasks)
    db.commit()
    # db.refresh(new_tasks)
    tasks_inserted_record = new_tasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_inserted_record": tasks_inserted_record},
    }
    return res


async def put_tasks_id(db: Session, raw_data: schemas.PutTasksId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    title: str = raw_data.title
    priority: int = raw_data.priority
    is_completed: int = raw_data.is_completed
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))
    tasks_edited_record = query.first()

    if tasks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "user_id": user_id,
            "priority": priority,
            "is_completed": is_completed,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(tasks_edited_record, key, value)

        db.commit()

        # db.refresh(tasks_edited_record)

        tasks_edited_record = (
            tasks_edited_record.to_dict()
            if hasattr(tasks_edited_record, "to_dict")
            else vars(tasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_edited_record": tasks_edited_record},
    }
    return res


async def delete_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tasks_deleted = record_to_delete.to_dict()
    else:
        tasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_deleted": tasks_deleted},
    }
    return res


async def get_backgrounds(db: Session):

    query = db.query(models.Backgrounds)

    backgrounds_all = query.all()
    backgrounds_all = (
        [new_data.to_dict() for new_data in backgrounds_all]
        if backgrounds_all
        else backgrounds_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"backgrounds_all": backgrounds_all},
    }
    return res


async def post_audio_tracks(db: Session, raw_data: schemas.PostAudioTracks):
    title: str = raw_data.title
    file_url: str = raw_data.file_url
    is_default: int = raw_data.is_default
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "file_url": file_url,
        "is_default": is_default,
        "created_at_dt": created_at_dt,
    }
    new_audio_tracks = models.AudioTracks(**record_to_be_added)
    db.add(new_audio_tracks)
    db.commit()
    # db.refresh(new_audio_tracks)
    audio_tracks_inserted_record = new_audio_tracks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audio_tracks_inserted_record": audio_tracks_inserted_record},
    }
    return res
