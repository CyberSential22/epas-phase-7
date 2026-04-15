from flask import Blueprint, render_template, redirect, url_for, flash, request, send_file
from flask_login import login_required, current_user
from app.models.event import Event
from app.models.audit import AuditLog
from sqlalchemy.orm import joinedload
from datetime import datetime
import pandas as pd
import io
import os

user_bp = Blueprint('user', __name__)

@user_bp.route('/report/download')
@login_required
def download_my_report():
    """Generate Excel report of current user's events."""
    events = Event.query.filter_by(created_by=current_user.id).all()
    
    data = []
    for event in events:
        data.append({
            'Reference ID': event.reference_id,
            'Title': event.title,
            'Status': event.status.value,
            'Event Date': event.event_date.strftime('%Y-%m-%d'),
            'Venue': event.venue,
            'Budget (₹)': event.budget,
            'Created At': event.created_at.strftime('%Y-%m-%d %H:%M:%S')
        })
    
    df = pd.DataFrame(data)
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='My Events')
    
    output.seek(0)
    
    return send_file(
        output,
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        as_attachment=True,
        download_name=f'My_Events_Report_{datetime.now().strftime("%Y%m%d")}.xlsx'
    )


@user_bp.route('/track-status')
@login_required
def track_status():
    """
    Unified Track Status page for all roles.
    Shows events created by the user OR events currently pending their role's review.
    """
    from app.utils.search import apply_search_and_pagination
    from app.models.event import EventStatus
    
    # Base query: events created by this user
    query = Event.query.filter(Event.created_by == current_user.id)
    
    # Also include events where user is current approver (based on role)
    if current_user.role.name == 'Faculty':
        query = Event.query.filter(
            (Event.created_by == current_user.id) | 
            (Event.status == EventStatus.Pending_Faculty)
        )
    elif current_user.role.name == 'DeptHead':
        query = Event.query.filter(
            (Event.created_by == current_user.id) | 
            (Event.status == EventStatus.Pending_Head)
        )
    elif current_user.role.name == 'Admin':
        query = Event.query.filter(
            (Event.created_by == current_user.id) | 
            (Event.status == EventStatus.Pending_Admin) |
            (Event.escalated_to_admin == True)
        )
        
    pagination, search_query = apply_search_and_pagination(
        query.order_by(Event.created_at.desc()),
        Event,
        search_fields=['title', 'reference_id']
    )
    
    return render_template('student/track_status_list.html', 
                         pagination=pagination, 
                         search_query=search_query)
