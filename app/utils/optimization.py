"""
Performance Optimization Utilities - Phase 7
Provides helper functions for SQLAlchemy query optimization using Eager Loading.
Objective 3: N+1 Query Resolution.
"""
from sqlalchemy.orm import joinedload, selectinload
from app.models.event import Event
from app.models.user import User

def get_event_with_creator_and_approvals(event_id):
    """
    Objective 3: Eliminate N+1 query problem by fetching relationships eagerly.
    Uses joinedload for Many-to-One and selectinload for One-to-Many.
    """
    return Event.query.options(
        joinedload(Event.creator),
        selectinload('approval_logs') # Assuming Event has a relationship named approval_logs
    ).get(event_id)

def get_all_events_optimized():
    """
    Fetches all events including creator details in a single SQL JOIN.
    Ideal for list-heavy views like Admin Dashboard.
    """
    return Event.query.options(joinedload(Event.creator)).all()

def set_cache_control_headers(response, max_age=3600):
    """
    Objective 3: Static Asset Optimization.
    Adds Cache-Control headers to reduce server round-trips.
    """
    response.headers['Cache-Control'] = f'public, max-age={max_age}'
    return response

def get_paginated_events_optimized(page, per_page=10):
    """
    Optimized pagination for list views.
    """
    return Event.query.options(joinedload(Event.creator)).paginate(
        page=page, per_page=per_page, error_out=False
    )
