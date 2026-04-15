# Project File Tree

```text
.
├── .env
├── .gitignore
├── A Web-Based Institutional Workflow Automation Platform.pdf
├── SYNOPSIS REPORT - Copy1.pdf
├── add_last_login_column.py
├── app
│   ├── __init__.py
│   ├── blueprints
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── approvals.py
│   │   ├── auth.py
│   │   ├── dept_head.py
│   │   ├── events.py
│   │   ├── faculty.py
│   │   ├── main.py
│   │   └── user.py
│   ├── config.py
│   ├── error_handlers.py
│   ├── forms
│   │   ├── auth_form.py
│   │   └── event_form.py
│   ├── models
│   │   ├── approval.py
│   │   ├── audit.py
│   │   ├── config.py
│   │   ├── department.py
│   │   ├── event.py
│   │   └── user.py
│   ├── routes
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── auth.py
│   │   ├── event.py
│   │   └── main.py
│   ├── services
│   ├── static
│   │   ├── css
│   │   │   └── style.css
│   │   ├── favicon.ico
│   │   ├── images
│   │   │   ├── favicon.png
│   │   │   ├── logo.png
│   │   │   └── maintenance.png
│   │   ├── js
│   │   │   └── password_strength.js
│   │   └── uploads
│   │       └── profiles
│   │           └── user_6_1773595675.jpg
│   ├── templates
│   │   ├── about.html
│   │   ├── admin
│   │   │   ├── admin_dashboard.html
│   │   │   ├── all_events.html
│   │   │   ├── audit_logs.html
│   │   │   ├── create_user.html
│   │   │   ├── dashboard.html
│   │   │   ├── flagged_accounts.html
│   │   │   ├── manage_users.html
│   │   │   ├── reassign_events.html
│   │   │   ├── system_settings.html
│   │   │   ├── users.html
│   │   │   └── workflow_analytics.html
│   │   ├── auth
│   │   │   ├── login.html
│   │   │   ├── profile_settings.html
│   │   │   └── register.html
│   │   ├── base.html
│   │   ├── dept_head
│   │   │   ├── dashboard.html
│   │   │   ├── dept_approved.html
│   │   │   ├── dept_head_dashboard.html
│   │   │   ├── dept_rejected.html
│   │   │   ├── forward_admin.html
│   │   │   ├── pending_dept.html
│   │   │   └── review.html
│   │   ├── errors
│   │   │   ├── 400.html
│   │   │   ├── 403.html
│   │   │   ├── 404.html
│   │   │   ├── 429.html
│   │   │   ├── 500.html
│   │   │   ├── 503.html
│   │   │   └── csrf_error.html
│   │   ├── event
│   │   │   └── create.html
│   │   ├── events
│   │   │   ├── confirmation.html
│   │   │   ├── create.html
│   │   │   ├── edit.html
│   │   │   └── placeholder.html
│   │   ├── faculty
│   │   │   ├── dashboard.html
│   │   │   ├── faculty_approved.html
│   │   │   ├── faculty_dashboard.html
│   │   │   ├── faculty_rejected.html
│   │   │   ├── forward_to_dept.html
│   │   │   ├── pending_faculty.html
│   │   │   └── review.html
│   │   ├── index.html
│   │   ├── layout.html
│   │   ├── main
│   │   │   ├── about.html
│   │   │   ├── dashboard.html
│   │   │   ├── help_support.html
│   │   │   └── index.html
│   │   ├── shared
│   │   │   ├── event_status_badge.html
│   │   │   ├── pagination.html
│   │   │   ├── review_form.html
│   │   │   └── search_filter.html
│   │   ├── student
│   │   │   ├── create_report.html
│   │   │   ├── my_reports.html
│   │   │   ├── student_dashboard.html
│   │   │   ├── track_status.html
│   │   │   └── track_status_list.html
│   │   └── user
│   └── utils
│       ├── audit_helper.py
│       ├── decorators.py
│       ├── logger.py
│       ├── notification_service.py
│       ├── optimization.py
│       ├── pdf_helper.py
│       ├── search.py
│       ├── security.py
│       └── workflow.py
├── check_db_uri.py
├── config.py
├── error.log
├── fix_roles.py
├── implementation_plan.md
├── migrate_phase6_extras.py
├── phase5_summary.md.resolved
├── phase6_security_checklist.md.resolved
├── quick_server.bat
├── requirements.txt
├── run.py
├── run_server.bat
├── scripts
│   ├── migrate_v7.py
│   └── reset_system.py
├── seed_data.py
├── seed_phase4.py
├── seed_phase5.py
└── setup.sh
```
