"""
Faculty Blueprint - Phase 6
Handles Faculty Advisor review with search, pagination, audit logging,
and comment sanitization for XSS prevention.
"""
from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from sqlalchemy.orm import joinedload
from app import limiter
from app.models.event import Event, EventStatus
from app.utils.decorators import role_required
from app.utils.workflow import transition_status
from app.utils.search import apply_search_and_pagination
from app.utils.audit_helper import log_action
from app.utils.security import sanitize_comment

faculty_bp = Blueprint('faculty', __name__)


@faculty_bp.route('/dashboard')
@login_required
@role_required('Faculty')
def dashboard():
    """List events pending faculty approval with stats."""
    from datetime import datetime, timedelta
    from sqlalchemy import func
    
    # Base query for pending reviews
    query = Event.query.options(
        joinedload(Event.creator)
    ).filter_by(status=EventStatus.Pending_Faculty)

    pagination, search_query = apply_search_and_pagination(
        query,
        Event,
        search_fields=['title', 'venue']
    )

    # Real-time Metrics (Task #8, #11)
    from app.models.approval import Approval, ApprovalDecision
    
    pending_count = Event.query.filter_by(status=EventStatus.Pending_Faculty).count()
    
    # Decisions by this faculty
    approved_count = Approval.query.filter_by(
        approver_id=current_user.id, 
        decision=ApprovalDecision.Approved
    ).count()
    
    rejected_count = Approval.query.filter_by(
        approver_id=current_user.id, 
        decision=ApprovalDecision.Rejected
    ).count()

    total_handled = approved_count + rejected_count

    return render_template('faculty/faculty_dashboard.html',
                           pagination=pagination,
                           search_query=search_query,
                           pending_count=pending_count,
                           approved_count=approved_count,
                           rejected_count=rejected_count,
                           total_handled=total_handled)


@faculty_bp.route('/review/<int:event_id>', methods=['GET'])
@login_required
@role_required('Faculty')
def review(event_id):
    """View details and decision form for an event."""
    event = Event.query.options(joinedload(Event.creator)).get_or_404(event_id)

    if event.status != EventStatus.Pending_Faculty:
        flash("This event is not awaiting your review.", "warning")
        return redirect(url_for('faculty.dashboard'))
    return render_template('faculty/review.html', event=event)


@faculty_bp.route('/decide/<int:event_id>', methods=['POST'])
@login_required
@role_required('Faculty')
@limiter.limit("100 per day", error_message="You have reached your daily review limit. Please try again tomorrow.")
def decide(event_id):
    """Process the approval decision with sanitized comments and audit logging."""
    event = Event.query.get_or_404(event_id)
    decision = request.form.get('decision')
    raw_comments = request.form.get('comments', '')

    # Sanitize comments before processing
    comments = sanitize_comment(raw_comments)

    success, message = transition_status(event, decision, current_user, comments)
    if success:
        # Map decision to audit action type
        if decision == 'Approve':
            audit_action = 'APPROVE'
        elif decision == 'Reject':
            audit_action = 'REJECT'
        else:
            audit_action = 'STATUS_CHANGE'

        log_action(
            audit_action,
            'EVENT',
            event.id,
            f"Faculty {current_user.username} decision: {decision}. Comments: {comments}"
        )
        flash(message, "success")
    else:
        flash(message, "danger")
        return redirect(url_for('faculty.review', event_id=event.id))

    return redirect(url_for('faculty.dashboard'))
