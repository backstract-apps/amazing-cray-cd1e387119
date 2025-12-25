from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_background_id: Optional[int]=None
    current_audio_track_id: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_background_id: Optional[int]=None
    current_audio_track_id: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[int]=None
    is_completed: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadTasks(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[int]=None
    is_completed: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FocusSessions(BaseModel):
    user_id: Optional[int]=None
    task_id: Optional[int]=None
    duration_minutes: Optional[int]=None
    session_type: Optional[str]=None
    completed_at_dt: Optional[Any]=None


class ReadFocusSessions(BaseModel):
    user_id: Optional[int]=None
    task_id: Optional[int]=None
    duration_minutes: Optional[int]=None
    session_type: Optional[str]=None
    completed_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Backgrounds(BaseModel):
    name: Optional[str]=None
    image_url: Optional[str]=None
    is_default: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadBackgrounds(BaseModel):
    name: Optional[str]=None
    image_url: Optional[str]=None
    is_default: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AudioTracks(BaseModel):
    title: Optional[str]=None
    file_url: Optional[str]=None
    is_default: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadAudioTracks(BaseModel):
    title: Optional[str]=None
    file_url: Optional[str]=None
    is_default: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutAudioTracksId(BaseModel):
    id: int = Field(...)
    title: Optional[str]=None
    file_url: Optional[str]=None
    is_default: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBackgrounds(BaseModel):
    name: Optional[str]=None
    image_url: Optional[str]=None
    is_default: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_background_id: Optional[int]=None
    current_audio_track_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_background_id: Optional[int]=None
    current_audio_track_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFocusSessionsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    task_id: Optional[int]=None
    duration_minutes: Optional[int]=None
    session_type: Optional[str]=None
    completed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFocusSessions(BaseModel):
    user_id: Optional[int]=None
    task_id: Optional[int]=None
    duration_minutes: Optional[int]=None
    session_type: Optional[str]=None
    completed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBackgroundsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    image_url: Optional[str]=None
    is_default: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[int]=None
    is_completed: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[int]=None
    is_completed: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAudioTracks(BaseModel):
    title: Optional[str]=None
    file_url: Optional[str]=None
    is_default: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAudioTracksIdQueryParams(BaseModel):
    """Query parameter validation for get_audio_tracks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFocusSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_focus_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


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


class DeleteAudioTracksIdQueryParams(BaseModel):
    """Query parameter validation for delete_audio_tracks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFocusSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_focus_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBackgroundsIdQueryParams(BaseModel):
    """Query parameter validation for delete_backgrounds_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBackgroundsIdQueryParams(BaseModel):
    """Query parameter validation for get_backgrounds_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
