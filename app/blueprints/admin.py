"""
Admin Blueprint - Phase 6
Handles administrative tasks, system-wide overview, audit logging,
user management (delete/deactivate with orphan protection), and event reassignment.
"""
from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_login import login_required, current_user
from sqlalchemy.orm import joinedload
from sqlalchemy import func
from app import db, limiter
from app.utils.decorators import role_required
from app.utils.audit_helper import log_action
from app.models.user import User, UserRole
from app.models.event import Event, EventStatus
from app.models.approval import Approval
from app.models.audit import AuditLog
from app.models.config import SystemConfiguration
from app.models.department import Department
from app.utils.search import apply_search_and_pagination
from app.utils.notification_service import NotificationService
from app.utils.workflow import transition_status
from app.utils.security import sanitize_comment
import re
import bleach
import pandas as pd
import hashlib
import io
import os
from flask import send_file
from datetime import datetime
import phonenumbers
from phonenumbers import NumberParseException
import dns.resolver
from werkzeug.security import generate_password_hash

admin_bp = Blueprint('admin', __name__)


# ── Admin Dashboard ─────────────────────────────────────────────────
@admin_bp.route('/dashboard')
@login_required
@role_required('Admin')
def dashboard():
    """System-wide overview for Administrators with aggregated stats."""
    # Real Metrics
    user_count = User.query.count()
    event_count = Event.query.count()
    pending_count = Event.query.filter(Event.status.in_([
        EventStatus.Pending_Faculty, EventStatus.Pending_Head, EventStatus.Pending_Admin
    ])).count()
    
    # Total budget of approved events
    total_budget = db.session.query(func.sum(Event.budget)).filter(
        Event.status == EventStatus.Approved
    ).scalar() or 0.0

    escalated_events = Event.query.options(joinedload(Event.creator)).filter_by(
        status=EventStatus.Pending_Admin
    ).all()
    
    escalated_count = len(escalated_events)
    approved_count = Event.query.filter(Event.status == EventStatus.Approved).count()

    # Recent Events with Joined Loads (Optimization)
    recent_events = Event.query.options(
        joinedload(Event.creator)
    ).order_by(Event.created_at.desc()).limit(10).all()

    # Escalated Events
    escalated_events = Event.query.filter_by(status=EventStatus.Pending_Admin).options(joinedload(Event.creator)).all()

    # Recent Audit Logs (Task #16: Limit to 3)
    recent_logs = AuditLog.query.options(
        joinedload(AuditLog.user)
    ).order_by(AuditLog.timestamp.desc()).limit(3).all()

    # Security Alert Check (Task #21)
    integrity_compromised = False
    last_verified_hash = SystemConfiguration.get_setting('last_verified_hash', '')
    if last_verified_hash:
        hasher = hashlib.sha256()
        logs = AuditLog.query.order_by(AuditLog.timestamp.asc()).all()
        for log in logs:
            log_data = f"{log.id}|{log.timestamp}|{log.user_id}|{log.action_type}|{log.details}"
            hasher.update(log_data.encode('utf-8'))
        if hasher.hexdigest() != last_verified_hash:
            integrity_compromised = True

    return render_template('admin/dashboard.html',
                           user_count=user_count,
                           event_count=event_count,
                           pending_count=pending_count,
                           escalated_count=escalated_count,
                           approved_count=approved_count,
                           total_budget=total_budget,
                           recent_events=recent_events,
                           escalated_events=escalated_events,
                           recent_logs=recent_logs,
                           integrity_compromised=integrity_compromised)


# ── Audit Logs ──────────────────────────────────────────────────────
@admin_bp.route('/audit-logs')
@login_required
@role_required('Admin')
def audit_logs():
    """Viewable only by Admins. Display filterable table of all actions."""
    query = AuditLog.query.options(joinedload(AuditLog.user))

    pagination, search_query = apply_search_and_pagination(
        query,
        AuditLog,
        search_fields=['details', 'action_type', 'entity_type'],
        filter_params={'action_type': request.args.get('action_type')}
    )

    return render_template('admin/audit_logs.html',
                           pagination=pagination,
                           search_query=search_query)


@admin_bp.route('/audit/export')
@login_required
@role_required('Admin')
def export_audit_logs():
    """Export Audit Logs to Excel."""
    logs = AuditLog.query.options(joinedload(AuditLog.user)).order_by(AuditLog.timestamp.desc()).all()
    
    data = []
    for log in logs:
        data.append({
            'Timestamp': log.timestamp.strftime('%Y-%m-%d %H:%M:%S'),
            'User': log.display_username,
            'Action': log.action_type,
            'Entity': f"{log.entity_type} ({log.entity_id})" if log.entity_type else 'N/A',
            'Details': log.details,
            'IP Address': log.ip_address
        })
    
    df = pd.DataFrame(data)
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Audit Logs')
    
    output.seek(0)
    
    return send_file(
        output,
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        as_attachment=True,
        download_name=f'Audit_Logs_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xlsx'
    )


@admin_bp.route('/audit/verify')
@login_required
@role_required('Admin')
def verify_audit_integrity():
    """Verify integrity of Audit logs using SHA-256 hashing."""
    logs = AuditLog.query.order_by(AuditLog.timestamp.asc()).all()
    
    # Calculate current master hash
    hasher = hashlib.sha256()
    for log in logs:
        log_data = f"{log.id}|{log.timestamp}|{log.user_id}|{log.action_type}|{log.details}"
        hasher.update(log_data.encode('utf-8'))
    
    current_hash = hasher.hexdigest()
    last_verified_hash = SystemConfiguration.get_setting('last_verified_hash', '')
    
    if not last_verified_hash:
        # First time verification, save the current hash
        SystemConfiguration.set_setting('last_verified_hash', current_hash, "Last verified audit trail hash")
        flash("Initial integrity hash established. Audit Trail Integrity Verified.", "success")
        return redirect(url_for('admin.audit_logs'))
    
    if current_hash == last_verified_hash:
        flash("Audit Trail Integrity Verified.", "success")
    else:
        # Log this mismatch
        log_action('INTEGRITY_FAILURE', 'SYSTEM', 0, "TAMPERING DETECTED: Log integrity compromised.")
        flash("TAMPERING DETECTED: Log integrity compromised.", "danger")
    
    return redirect(url_for('admin.audit_logs'))


@admin_bp.route('/audit/reset-integrity', methods=['POST'])
@login_required
@role_required('Admin')
def reset_audit_integrity():
    """
    Update the master hash after manual database corrections or expected changes.
    This establishes a new 'known good' state for the audit trail.
    """
    logs = AuditLog.query.order_by(AuditLog.timestamp.asc()).all()
    
    # Calculate current master hash
    hasher = hashlib.sha256()
    for log in logs:
        log_data = f"{log.id}|{log.timestamp}|{log.user_id}|{log.action_type}|{log.details}"
        hasher.update(log_data.encode('utf-8'))
    
    current_hash = hasher.hexdigest()
    
    # Log the action (this will change the hash for the NEXT check)
    log_action('INTEGRITY_RESET', 'SYSTEM', 0, "Admin manually reset audit trail integrity hash to current state.")
    db.session.commit()
    
    # Master record in system configuration
    SystemConfiguration.set_setting('last_verified_hash', current_hash, "Last manually verified audit trail hash")
    
    # Phase 8 Task #9: Trigger real notifications to all admins
    NotificationService.notify_tampering_alert()
    
    flash("Master Integrity Hash has been reset to current state.", "success")
    return redirect(url_for('admin.audit_logs'))


@admin_bp.route('/audit/clear', methods=['POST'])
@login_required
@role_required('Admin')
def clear_audit_logs():
    """Clear all audit logs after archiving to CSV."""
    confirm_text = request.form.get('confirm_text')
    if confirm_text != 'DELETE':
        flash("Confirmation failed. Type 'DELETE' to confirm clearing logs.", "warning")
        return redirect(url_for('admin.audit_logs'))

    # Archive to CSV first
    import csv
    from io import StringIO
    
    logs = AuditLog.query.options(joinedload(AuditLog.user)).all()
    si = StringIO()
    cw = csv.writer(si)
    cw.writerow(['Timestamp', 'User', 'Action', 'Entity', 'Details', 'IP'])
    
    for l in logs:
        cw.writerow([l.timestamp, l.display_username, l.action_type, f"{l.entity_type}({l.entity_id})", l.details, l.ip_address])
    
    backup_dir = os.path.join('instance', 'backups')
    if not os.path.exists(backup_dir):
        os.makedirs(backup_dir)
    
    filename = f"audit_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    with open(os.path.join(backup_dir, filename), 'w') as f:
        f.write(si.getvalue())

    # Log the action BEFORE clearing
    log_action('CLEAR_AUDIT', 'SYSTEM', 0, f"Admin cleared audit logs. Backup saved as {filename}")
    db.session.commit()
    
    # Get all log IDs except the very last one (which is the CLEAR_AUDIT log)
    last_log = AuditLog.query.order_by(AuditLog.id.desc()).first()
    if last_log:
        AuditLog.query.filter(AuditLog.id != last_log.id).delete()
        db.session.commit()
        
        # Reset integrity hash because logs changed
        hasher = hashlib.sha256()
        log_data = f"{last_log.id}|{last_log.timestamp}|{last_log.user_id}|{last_log.action_type}|{last_log.details}"
        hasher.update(log_data.encode('utf-8'))
        SystemConfiguration.set_setting('last_verified_hash', hasher.hexdigest())

    flash(f"Audit logs cleared. Backup saved to {filename}.", "success")
    return redirect(url_for('admin.audit_logs'))


# ── User Management ────────────────────────────────────────────────
@admin_bp.route('/users')
@login_required
@role_required('Admin')
def list_users():
    """List all users with search and pagination."""
    query = User.query
    pagination, search_query = apply_search_and_pagination(
        query,
        User,
        search_fields=['username', 'email', 'department']
    )
    return render_template('admin/manage_users.html',
                           pagination=pagination,
                           search_query=search_query)


@admin_bp.route('/manage-users')
@login_required
@role_required('Admin')
def manage_users():
    """Alias for list_users."""
    return list_users()

@admin_bp.route('/users/export')
@login_required
@role_required('Admin')
def export_users():
    """Export Users to Excel."""
    users = User.query.order_by(User.username).all()
    
    data = []
    for user in users:
        data.append({
            'User ID': user.id,
            'Username': user.username,
            'Full Name': user.full_name,
            'Email': user.email,
            'Role': user.role.value if user.role else 'N/A',
            'Department': user.department,
            'Contact Method': user.contact_number,
            'Status': 'Active' if user.is_active else 'Inactive',
            'Last Login': user.last_login.strftime('%Y-%m-%d %H:%M:%S') if user.last_login else 'Never'
        })
    
    df = pd.DataFrame(data)
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Users')
    
    output.seek(0)
    
    # Audit log the export
    log_action('EXPORT', 'SYSTEM', current_user.id, "Admin exported user list to Excel.")
    
    return send_file(
        output,
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        as_attachment=True,
        download_name=f'User_Directory_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xlsx'
    )

@admin_bp.route('/users/create', methods=['GET', 'POST'])
@login_required
@role_required('Admin')
@limiter.limit("10 per minute")
def create_user():
    """Admin can create new user accounts."""
    role_map = {
        'Student': UserRole.Student,
        'Faculty': UserRole.Faculty,
        'Department Head': UserRole.DeptHead,
        'Admin': UserRole.Admin,
        'Guest': UserRole.Guest
    }
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        email = request.form.get('email')
        full_name = request.form.get('full_name')
        role_val = request.form.get('role')
        department = request.form.get('department')
        country_code = request.form.get('country_code')
        phone_raw = request.form.get('contact_number')

        errors = []

        # 1. Basic Validation
        if not all([username, password, confirm_password, email, full_name, role_val, department, country_code, phone_raw]):
            errors.append("All fields are required.")
        
        # 2. Username Uniqueness
        if User.query.filter_by(username=username).first():
            errors.append("Username already exists.")

        # 3. Email Uniqueness and Format
        if User.query.filter_by(email=email).first():
            errors.append("Email already registered.")
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            errors.append("Invalid email format.")

        # 4. Password Match
        if password != confirm_password:
            errors.append("Passwords do not match.")

        # 5. Password Strength (Section 12.3)
        if len(password) < 8:
            errors.append("Password must be at least 8 characters long.")
        if not re.search(r"[a-z]", password) or not re.search(r"[A-Z]", password) or not re.search(r"[0-9]", password):
            errors.append("Password must contain mixed case letters (uppercase and lowercase) and numbers.")
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            errors.append("Password must contain at least one special character.")

        # 6. Data Sanitization (XSS Prevention)
        full_name = bleach.clean(full_name)
        department = bleach.clean(department)

        # 7. Email Domain Validation (Section 12.4)
        domain = email.split('@')[-1] if '@' in email else ''
        allowed_tlds = {
            'com', 'net', 'org', 'co', 'info', 'xyz', 'biz', 'ai', 'io', 'app', 'tech', 'site', 'online', 'shop', 'dev',
            'uk', 'de', 'in', 'us', 'ca', 'br', 'fr', 'jp', 'ru', 'tv',
            'edu', 'gov', 'pro', 'club', 'blog', 'store', 'studio', 'solutions', 'global', 'agency'
        }
        tld = domain.split('.')[-1].lower() if '.' in domain else ''
        if tld not in allowed_tlds:
            errors.append("Invalid email domain TLD. Please use a recognized professional extension.")
        else:
            try:
                dns.resolver.resolve(domain, 'MX')
            except:
                errors.append("Invalid email domain: No mail server found.")

        # 8. Contact Number Validation
        full_number = f"{country_code}{phone_raw}"
        try:
            parsed_number = phonenumbers.parse(full_number, None)
            if not phonenumbers.is_valid_number(parsed_number):
                errors.append("Invalid phone number format for selected country.")
            else:
                final_phone = phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.E164)
        except NumberParseException:
            errors.append("Could not parse phone number.")

        if errors:
            for error in errors:
                flash(error, "danger")
            return render_template('admin/create_user.html', 
                                   values=request.form, 
                                   roles=role_map.keys())

        # 9. Success: Create User
        new_user = User(
            username=username,
            full_name=full_name,
            email=email,
            role=role_map[role_val],
            department=department,
            contact_number=final_phone,
            is_active=True
        )
        new_user.set_password(password)
        
        db.session.add(new_user)
        db.session.commit()

        # 10. Audit Logging
        log_action('CREATE_USER', 'USER', new_user.id, 
                   f"Admin created user {username} with role {role_val}.")
        flash(f"User '{username}' created successfully.", "success")
        return redirect(url_for('admin.list_users'))

    return render_template('admin/create_user.html', roles=role_map.keys())

@admin_bp.route('/update_role/<int:user_id>', methods=['POST'])
@login_required
@role_required('Admin')
def update_role(user_id):
    """Update a user's role."""
    user = User.query.get_or_404(user_id)
    if user.id == current_user.id:
        flash("You cannot change your own role.", "danger")
        return redirect(url_for('admin.list_users'))

    new_role_val = request.form.get('new_role')
    
    # Map string value back to Enum
    role_map = {
        'Student': UserRole.Student,
        'Faculty': UserRole.Faculty,
        'Department Head': UserRole.DeptHead,
        'Admin': UserRole.Admin,
        'Guest': UserRole.Guest
    }
    
    if new_role_val in role_map:
        old_role = user.role.value
        user.role = role_map[new_role_val]
        db.session.commit()
        log_action('EDIT', 'USER', user_id, f"Role updated from {old_role} to {new_role_val} for {user.username}")
        flash(f"Role updated successfully for {user.username}.", "success")
    else:
        flash("Invalid role selected.", "danger")
        
    return redirect(url_for('admin.list_users'))


# ── All Events ──────────────────────────────────────────────────────
@admin_bp.route('/all-reports')
@login_required
@role_required('Admin')
def all_events():
    """View all events in the system with advanced filtering."""
    query = Event.query.options(joinedload(Event.creator))
    
    # ── Advanced Filters ──────────────────────────────────────────
    status = request.args.get('status')
    event_type = request.args.get('event_type')
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    
    if status and status != 'All':
        query = query.filter(Event.status == status)
    
    if event_type and event_type != 'All':
        query = query.filter(Event.event_type == event_type)
        
    if start_date:
        try:
            sd = datetime.strptime(start_date, '%Y-%m-%d').date()
            query = query.filter(Event.event_date >= sd)
        except ValueError: pass
        
    if end_date:
        try:
            ed = datetime.strptime(end_date, '%Y-%m-%d').date()
            query = query.filter(Event.event_date <= ed)
        except ValueError: pass

    pagination, search_query = apply_search_and_pagination(
        query, Event, search_fields=['title', 'venue']
    )
    return render_template('admin/all_events.html',
                           pagination=pagination,
                           search_query=search_query,
                           current_status=status,
                           current_type=event_type,
                           start_date=start_date,
                           end_date=end_date,
                           event_statuses=EventStatus)


@admin_bp.route('/events/delete/<int:event_id>', methods=['POST'])
@login_required
@role_required('Admin')
def delete_event(event_id):
    """Admin can delete any event. Cascade handles approvals."""
    event = Event.query.get_or_404(event_id)
    title = event.title
    ref_id = event.reference_id

    # Audit Logging
    log_action('DELETE', 'EVENT', event_id, f"Admin deleted event: {title} (Ref: {ref_id})")
    
    db.session.delete(event)
    db.session.commit()
    
    flash(f"Event '{title}' ({ref_id}) deleted successfully.", "success")
    return redirect(url_for('admin.all_events'))


# ── Workflow Analytics ──────────────────────────────────────────────
@admin_bp.route('/workflow-analytics')
@login_required
@role_required('Admin')
def workflow_analytics():
    """Workflow analytics + Department Management dashboard."""
    departments = Department.query.order_by(Department.name).all()
    
    # Calculate all users and their pending mock-counts based on department routing
    eligible_users = User.query.filter(User.is_active == True).order_by(User.role, User.username).all()
    for u in eligible_users:
        if u.role == UserRole.Faculty:
            # Events in Pending_Faculty created by users in the same department
            u.pending_count = Event.query.join(User, Event.created_by == User.id).filter(
                Event.status == EventStatus.Pending_Faculty,
                User.department == u.department
            ).count() if u.department else 0
        elif u.role == UserRole.DeptHead:
            # Events in Pending_Head created by users in the same department
            u.pending_count = Event.query.join(User, Event.created_by == User.id).filter(
                Event.status == EventStatus.Pending_Head,
                User.department == u.department
            ).count() if u.department else 0
        else:
            u.pending_count = 0

    return render_template('admin/workflow_analytics.html', departments=departments, eligible_users=eligible_users)


@admin_bp.route('/transfer-approvals', methods=['POST'])
@login_required
@role_required('Admin')
def transfer_approvals():
    """Transfer pending approvals from one approver to a successor."""
    from_user_id = request.form.get('from_user_id')
    to_user_id = request.form.get('to_user_id')

    if not from_user_id or not to_user_id:
        flash("Both users must be selected.", "danger")
        return redirect(url_for('admin.workflow_analytics'))

    if from_user_id == to_user_id:
        flash("Cannot transfer to self.", "danger")
        return redirect(url_for('admin.workflow_analytics'))

    from_user = User.query.get(from_user_id)
    to_user = User.query.get(to_user_id)

    if not from_user or not to_user:
        flash("Selected user(s) not found in the database.", "danger")
        return redirect(url_for('admin.workflow_analytics'))

    if from_user.role != to_user.role:
        flash("Role Mismatch: Cannot transfer approvals between different roles.", "danger")
        return redirect(url_for('admin.workflow_analytics'))

    if not from_user.is_active or not to_user.is_active:
        flash("Both users must be active to perform a transfer.", "danger")
        return redirect(url_for('admin.workflow_analytics'))

    from_dept = from_user.department
    status_filter = EventStatus.Pending_Faculty if from_user.role == UserRole.Faculty else EventStatus.Pending_Head

    # Find the implicitly assigned events based on department logic
    pending_events = Event.query.join(User, Event.created_by == User.id).filter(
        Event.status == status_filter,
        User.department == from_dept
    ).all()
    count = len(pending_events)

    if count == 0:
        flash("Source user has no pending events to transfer.", "warning")
        return redirect(url_for('admin.workflow_analytics'))

    # Execute transfer via department routing inheritance
    to_user.department = from_dept
    from_user.department = None  # Nullify so they have 0 pending queue
    
    db.session.commit()

    import json
    for event in pending_events:
        details = json.dumps({
            "from_user_id": from_user.id,
            "from_username": from_user.username,
            "to_user_id": to_user.id,
            "to_username": to_user.username,
            "reason": "Role Succession",
            "event_id": event.id
        })
        log_action('Approval Reassigned', 'EVENT', event.id, details)

    summary_details = json.dumps({
        "from_user_id": from_user.id,
        "to_user_id": to_user.id,
        "count_transferred": count
    })
    log_action('Bulk Approval Transfer', 'SYSTEM', 0, summary_details)

    flash(f"Successfully transferred {count} pending approvals from {from_user.username} to {to_user.username}.", "success")
    return redirect(url_for('admin.workflow_analytics'))


# ── Delete User (Orphan-Safe) ───────────────────────────────────────
@admin_bp.route('/users/delete/<int:user_id>', methods=['POST'])
@login_required
@role_required('Admin')
def delete_user(user_id):
    """
    Delete a user. Events are cascade-deleted automatically.
    AuditLog entries are preserved (user_id set to NULL, username_snapshot retained).
    Approval records keep approver_id = NULL as historical records.
    """
    user = User.query.get_or_404(user_id)

    if user.id == current_user.id:
        flash("You cannot delete yourself.", "danger")
        return redirect(url_for('admin.list_users'))

    username = user.username
    user_role = user.role.value
    event_count = len(user.events)

    # PRESERVE AUDIT LOGS: Snapshot username and nullify user_id
    audit_logs_by_user = AuditLog.query.filter_by(user_id=user.id).all()
    for log in audit_logs_by_user:
        if not log.username_snapshot:
            log.username_snapshot = username
        log.user_id = None

    # PRESERVE APPROVALS: Nullify approver reference
    approvals_by_user = Approval.query.filter_by(approver_id=user.id).all()
    for approval in approvals_by_user:
        approval.approver_id = None

    # Events are CASCADE DELETED automatically via relationship

    # Audit log BEFORE deletion (while admin is still authenticated)
    log_action('DELETE', 'USER', user_id,
               f"Deleted user: {username} ({user_role}). "
               f"{event_count} event(s) cascade-deleted. Audit logs preserved.")

    db.session.delete(user)
    db.session.commit()

    flash(f"User '{username}' deleted. {event_count} event(s) removed. Audit history preserved.", "success")
    return redirect(url_for('admin.list_users'))


# ── Reassign Events ────────────────────────────────────────────────
@admin_bp.route('/reassign-events', methods=['GET', 'POST'])
@login_required
@role_required('Admin')
def reassign_events():
    """
    Reassign pending events from a deactivated/deleted user to a new approver.
    Useful when a faculty/dept head account is deactivated.
    """
    if request.method == 'POST':
        old_user_id = request.form.get('old_user_id')
        new_user_id = request.form.get('new_user_id')

        if not old_user_id or not new_user_id:
            flash("Please select both source and destination users.", "warning")
        elif old_user_id == new_user_id:
            flash("Source and destination users cannot be the same.", "warning")
        else:
            # Reassign created events
            events = Event.query.filter_by(created_by=int(old_user_id)).all()
            reassign_count = len(events)
            for e in events:
                e.created_by = int(new_user_id)

            db.session.commit()
            log_action('REASSIGN', 'USER', int(old_user_id),
                       f"Reassigned {reassign_count} events to user ID {new_user_id}")
            flash(f"Successfully reassigned {reassign_count} event(s).", "success")
            return redirect(url_for('admin.dashboard'))

    users = User.query.order_by(User.username).all()
    return render_template('admin/reassign_events.html', users=users)


# ── Toggle User Active Status ──────────────────────────────────────
@admin_bp.route('/users/toggle-status/<int:user_id>', methods=['POST'])
@login_required
@role_required('Admin')
def toggle_user_status(user_id):
    """Toggle user active status (activate/deactivate)."""
    user = User.query.get_or_404(user_id)

    if user.id == current_user.id:
        flash("You cannot deactivate yourself.", "warning")
    else:
        user.is_active = not user.is_active
        db.session.commit()

        action = "Activated" if user.is_active else "Deactivated"
        log_action('STATUS_CHANGE', 'USER', user_id,
                   f"{action} user: {user.username}")
        flash(f"User '{user.username}' has been {action.lower()}.", "info")
    return redirect(url_for('admin.list_users'))


# ── Export Events as CSV ────────────────────────────────────────────
@admin_bp.route('/export/events')
@login_required
@role_required('Admin')
def export_reports():
    """Export all events as CSV."""
    import csv
    from io import StringIO
    from flask import Response

    events = Event.query.options(joinedload(Event.creator)).all()
    si = StringIO()
    cw = csv.writer(si)
    cw.writerow(['Reference', 'Title', 'Creator', 'Status', 'Date', 'Budget (₹)', 'Urgent'])

    for event in events:
        cw.writerow([
            event.reference_id,
            event.title,
            event.creator.username if event.creator else 'Deleted User',
            event.status.value,
            event.event_date.strftime('%Y-%m-%d'),
            event.budget,
            'Yes' if event.is_urgent else 'No'
        ])

    output = si.getvalue()
    from datetime import datetime
    timestamp = datetime.now().strftime('%Y%m%d_%H%M')
    return Response(
        output,
        mimetype="text/csv",
        headers={"Content-disposition": f"attachment; filename=eventflow_master_reports_{timestamp}.csv"}
    )


@admin_bp.route('/config/maintenance/toggle', methods=['POST'])
@login_required
@role_required('Admin')
def toggle_maintenance_mode():
    """Toggle maintenance mode status."""
    current_mode = SystemConfiguration.get_setting('maintenance_mode', False)
    new_mode = not current_mode
    SystemConfiguration.set_setting('maintenance_mode', new_mode)
    
    msg = request.form.get('maintenance_message')
    if msg:
        SystemConfiguration.set_setting('maintenance_message', msg)
        
    status = "ENABLED" if new_mode else "DISABLED"
    log_action('CONFIG_CHANGE', 'SYSTEM', 0, f"Maintenance mode {status}")
    flash(f"Maintenance mode {status}.", "success")
    
    return redirect(url_for('admin.system_settings'))


@admin_bp.route('/config/cleanup', methods=['POST'])
@login_required
@role_required('Admin')
def manual_cleanup():
    """
    Permanently deletes rejected events older than 90 days.
    Simulates institutional data retention policy (Section 12.8).
    """
    from datetime import timedelta
    cutoff_date = datetime.now() - timedelta(days=90)
    
    # Identify eligible events
    rejected_events = Event.query.filter(
        Event.status == EventStatus.Rejected,
        Event.created_at < cutoff_date
    ).all()
    
    count = len(rejected_events)
    if count > 0:
        for event in rejected_events:
            db.session.delete(event)
        
        db.session.commit()
        log_action('DB_CLEANUP', 'SYSTEM', 0, f"Admin performed manual cleanup: {count} rejected events older than 90 days deleted.")
        flash(f"Cleanup successful. {count} old rejected records permanently removed.", "success")
    else:
        flash("No eligible rejected records found for cleanup (older than 90 days).", "info")
        
    return redirect(url_for('admin.system_settings'))


# ── System Settings ────────────────────────────────────────────────
@admin_bp.route('/system-settings')
@login_required
@role_required('Admin')
def system_settings():
    """System settings page."""
    maintenance_mode = SystemConfiguration.get_setting('maintenance_mode', False)
    maintenance_message = SystemConfiguration.get_setting('maintenance_message', '')
    return render_template('admin/system_settings.html', 
                           title="System Settings",
                           maintenance_mode=maintenance_mode,
                           maintenance_message=maintenance_message)


# ── Department Management (Phase 8 Task #10) ─────────────────────────
@admin_bp.route('/departments/add', methods=['POST'])
@login_required
@role_required('Admin')
def add_department():
    """Add a new department to the system."""
    name = request.form.get('department_name', '').strip()
    if not name:
        flash("Department name cannot be empty.", "warning")
        return redirect(url_for('admin.workflow_analytics'))
    
    name = bleach.clean(name)
    existing = Department.query.filter_by(name=name).first()
    if existing:
        flash(f"Department '{name}' already exists.", "warning")
        return redirect(url_for('admin.workflow_analytics'))
    
    dept = Department(name=name)
    db.session.add(dept)
    db.session.commit()
    log_action('CREATE', 'DEPARTMENT', dept.id, f"Created department: {name}")
    flash(f"Department '{name}' added successfully.", "success")
    return redirect(url_for('admin.workflow_analytics'))


@admin_bp.route('/departments/delete/<int:dept_id>', methods=['POST'])
@login_required
@role_required('Admin')
def delete_department(dept_id):
    """Delete a department from the system."""
    dept = Department.query.get_or_404(dept_id)
    name = dept.name
    db.session.delete(dept)
    db.session.commit()
    log_action('DELETE', 'DEPARTMENT', dept_id, f"Deleted department: {name}")
    flash(f"Department '{name}' removed.", "success")
    return redirect(url_for('admin.workflow_analytics'))


# ── Flagged Accounts (Phase 8 Task #10) ──────────────────────────────
@admin_bp.route('/flagged-accounts')
@login_required
@role_required('Admin')
def flagged_accounts():
    """View users flagged as GUEST / pending validation."""
    flagged_users = User.query.filter_by(role=UserRole.Guest).all()
    return render_template('admin/flagged_accounts.html', flagged_users=flagged_users)


@admin_bp.route('/flagged-accounts/approve/<int:user_id>', methods=['POST'])
@login_required
@role_required('Admin')
def approve_flagged_user(user_id):
    """Approve a flagged GUEST user — activate and assign Student role."""
    user = User.query.get_or_404(user_id)
    user.role = UserRole.Student
    user.is_active = True
    db.session.commit()
    log_action('APPROVE', 'USER', user_id, f"Approved flagged user: {user.username}. Role set to Student.")
    flash(f"User '{user.username}' approved and activated as Student.", "success")
    return redirect(url_for('admin.flagged_accounts'))


@admin_bp.route('/flagged-accounts/reject/<int:user_id>', methods=['POST'])
@login_required
@role_required('Admin')
def reject_flagged_user(user_id):
    """Reject a flagged GUEST user — deactivate the account."""
    user = User.query.get_or_404(user_id)
    user.is_active = False
    db.session.commit()
    log_action('REJECT', 'USER', user_id, f"Rejected flagged user: {user.username}. Account deactivated.")
    flash(f"User '{user.username}' rejected and deactivated.", "warning")
    return redirect(url_for('admin.flagged_accounts'))


# ── Admin Event Review (Phase 8) ──────────────────────────────────
@admin_bp.route('/event/<int:event_id>/review', methods=['GET'])
@login_required
@role_required('Admin')
def review_event(event_id):
    """View all details of a specific event for Admin review/oversight."""
    event = Event.query.options(
        joinedload(Event.creator),
        joinedload(Event.approvals).joinedload(Approval.approver)
    ).get_or_404(event_id)

    # Fetch audit logs related to this event
    audit_logs = AuditLog.query.filter(
        AuditLog.entity_type == 'EVENT',
        AuditLog.entity_id == event_id
    ).order_by(AuditLog.timestamp.desc()).all()

    return render_template('admin/admin_review_event.html', 
                           event=event, 
                           audit_logs=audit_logs)


@admin_bp.route('/event/<int:event_id>/decide', methods=['POST'])
@login_required
@role_required('Admin')
@limiter.limit("100 per day")
def decide_event(event_id):
    """Process Admin final decision for an event."""
    event = Event.query.get_or_404(event_id)
    decision = request.form.get('decision')
    raw_comments = request.form.get('comments', '')

    # Sanitize comments
    comments = sanitize_comment(raw_comments)

    success, message = transition_status(event, decision, current_user, comments)
    if success:
        # Audit log the decision
        audit_action = 'APPROVE' if decision == 'Approve' else 'REJECT' if decision == 'Reject' else 'STATUS_CHANGE'
        log_action(
            audit_action,
            'EVENT',
            event.id,
            f"Admin {current_user.username} decision: {decision}. Comments: {comments}"
        )
        flash(message, "success")
        
        # If notification system is active, notify the creator
        # NotificationService.notify_event_status_change(event)
    else:
        flash(message, "danger")
        return redirect(url_for('admin.review_event', event_id=event.id))

    return redirect(url_for('admin.dashboard'))
