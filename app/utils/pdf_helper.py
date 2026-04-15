"""
PDF Generator - Phase 8
Themed PDF generation for Event Confirmation Reports and Workflow Status Reports.
Includes project branding, submitter contact details, and timeline view.
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether
)
from io import BytesIO
from datetime import datetime

# ── Project Theme Colors ────────────────────────────────────────────
PRIMARY = colors.HexColor("#2563eb")
PRIMARY_DARK = colors.HexColor("#1d4ed8")
TEXT_COLOR = colors.HexColor("#1e293b")
TEXT_MUTED = colors.HexColor("#64748b")
BG_LIGHT = colors.HexColor("#f8fafc")
BORDER_COLOR = colors.HexColor("#e2e8f0")
SUCCESS = colors.HexColor("#10b981")
DANGER = colors.HexColor("#ef4444")
WARNING = colors.HexColor("#f59e0b")


def _get_project_styles():
    """Return themed paragraph styles for PDFs."""
    styles = getSampleStyleSheet()

    brand_style = ParagraphStyle(
        'BrandStyle', parent=styles['Normal'],
        fontSize=18, textColor=PRIMARY, fontName='Helvetica-Bold',
        spaceAfter=2, alignment=1
    )
    subtitle_style = ParagraphStyle(
        'SubtitleStyle', parent=styles['Normal'],
        fontSize=9, textColor=TEXT_MUTED, alignment=1, spaceAfter=12
    )
    title_style = ParagraphStyle(
        'TitleStyle', parent=styles['Heading1'],
        fontSize=16, textColor=TEXT_COLOR, spaceAfter=8, alignment=1
    )
    section_style = ParagraphStyle(
        'SectionStyle', parent=styles['Heading2'],
        fontSize=11, textColor=PRIMARY_DARK, spaceBefore=14, spaceAfter=6,
        fontName='Helvetica-Bold'
    )
    normal_style = ParagraphStyle(
        'NormalCustom', parent=styles['Normal'],
        fontSize=9.5, textColor=TEXT_COLOR, leading=14
    )
    footer_style = ParagraphStyle(
        'FooterStyle', parent=styles['Normal'],
        fontSize=7.5, textColor=TEXT_MUTED, alignment=1
    )

    return {
        'brand': brand_style,
        'subtitle': subtitle_style,
        'title': title_style,
        'section': section_style,
        'normal': normal_style,
        'footer': footer_style,
    }


def _build_header(elements, styles):
    """Add project header/logo to PDF elements dynamically."""
    from app.models.config import SystemConfiguration
    inst_name = SystemConfiguration.get_setting('institution_name', 'Institutional Event System')
    
    elements.append(Paragraph(inst_name, styles['brand']))
    elements.append(Paragraph("Event Planner and Approval System", styles['subtitle']))
    elements.append(HRFlowable(width="100%", thickness=1, color=PRIMARY, spaceAfter=12))


def _build_footer_text(elements, styles):
    """Add footer with generation timestamp and dynamic institution name."""
    from app.models.config import SystemConfiguration
    inst_name = SystemConfiguration.get_setting('institution_name', 'Institutional Event System')
    
    elements.append(Spacer(1, 20))
    elements.append(HRFlowable(width="100%", thickness=0.5, color=BORDER_COLOR, spaceBefore=8, spaceAfter=6))
    elements.append(Paragraph(
        f"Generated on {datetime.now().strftime('%B %d, %Y at %I:%M %p')} — "
        f"{inst_name} | Confidential",
        styles['footer']
    ))


def _build_table(data, col_widths=None):
    """Build a consistently themed data table."""
    if col_widths is None:
        col_widths = [150, 330]
    t = Table(data, colWidths=col_widths)
    t.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 0.5, BORDER_COLOR),
        ('BACKGROUND', (0, 0), (0, -1), BG_LIGHT),
        ('TEXTCOLOR', (0, 0), (0, -1), TEXT_MUTED),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('PADDING', (0, 0), (-1, -1), 8),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    return t


# ═══════════════════════════════════════════════════════════════════
# Task #2: Event Confirmation PDF
# ═══════════════════════════════════════════════════════════════════
def generate_event_pdf(event):
    """Generate themed Event Confirmation Report PDF with submitter contact details."""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4,
                            topMargin=40, bottomMargin=40,
                            leftMargin=50, rightMargin=50)
    styles = _get_project_styles()
    elements = []

    # Header
    _build_header(elements, styles)

    # Title
    elements.append(Paragraph(
        f"Event Confirmation Report",
        styles['title']
    ))
    elements.append(Paragraph(
        f"Reference: {event.reference_id} &nbsp;|&nbsp; "
        f"Submitted: {event.created_at.strftime('%B %d, %Y at %I:%M %p') if event.created_at else 'N/A'}",
        styles['subtitle']
    ))
    elements.append(Spacer(1, 8))

    # Section: Submitter Details (Task #2 — contact info)
    elements.append(Paragraph("Submitter Details", styles['section']))
    if event.creator:
        submitter_data = [
            ["Full Name", event.creator.full_name or event.creator.username],
            ["Username", event.creator.username],
            ["Email Address", event.creator.email],
            ["Phone Number", event.creator.contact_number or 'Not Provided'],
            ["Department", event.creator.department or 'N/A'],
        ]
    else:
        submitter_data = [
            ["Submitter", "Deleted User — contact info unavailable"],
        ]
    elements.append(_build_table(submitter_data))
    elements.append(Spacer(1, 8))

    # Section 1: Basic Information
    elements.append(Paragraph("Section 1: Basic Information", styles['section']))
    data = [
        ["Event Title", event.title],
        ["Event Type", event.event_type],
        ["Venue", event.venue],
        ["Date", event.event_date.strftime('%B %d, %Y')],
        ["Timing", f"{event.start_time.strftime('%I:%M %p')} - {event.end_time.strftime('%I:%M %p')}"],
        ["Status", event.status.value.replace('_', ' ')],
        ["Description", Paragraph(event.description[:500] if event.description else 'N/A', styles['normal'])],
    ]
    elements.append(_build_table(data))
    elements.append(Spacer(1, 8))

    # Section 2: Audience & Participants
    elements.append(Paragraph("Section 2: Audience &amp; Participants", styles['section']))
    data = [
        ["Target Audience", event.audience_type],
        ["Expected Size", f"{event.audience_size} attendees"],
        ["External Guests", 'Yes' if event.is_external_audience else 'No'],
    ]
    elements.append(_build_table(data))
    elements.append(Spacer(1, 8))

    # Section 3: Resources & Budget
    elements.append(Paragraph("Section 3: Resources &amp; Budget", styles['section']))
    data = [
        ["Projector / Display", 'Required' if event.requires_projector else 'Not Required'],
        ["Microphone / Sound", 'Required' if event.requires_microphone else 'Not Required'],
        ["Live Streaming", 'Required' if event.requires_live_streaming else 'Not Required'],
        ["Security Personnel", 'Required' if event.requires_security else 'Not Required'],
        ["Estimated Budget", f"Rs. {event.budget:,.2f}"],
    ]
    if event.budget_breakdown:
        data.append(["Budget Breakdown", Paragraph(event.budget_breakdown[:300], styles['normal'])])
    elements.append(_build_table(data))
    elements.append(Spacer(1, 8))

    # Section 4: Urgency
    if event.is_urgent:
        elements.append(Paragraph("Priority Flag", styles['section']))
        elements.append(Paragraph(
            "<b>⚠ URGENT</b> — This event has been flagged as time-sensitive.",
            ParagraphStyle('Urgent', parent=styles['normal'], textColor=DANGER, fontSize=10)
        ))

    # Footer
    _build_footer_text(elements, styles)

    doc.build(elements)
    buffer.seek(0)
    return buffer


# ═══════════════════════════════════════════════════════════════════
# Task #5: Workflow Status Report PDF (Timeline View)
# ═══════════════════════════════════════════════════════════════════
def generate_workflow_status_pdf(event, approvals=None):
    """Generate themed Workflow Status Report PDF with vertical timeline view."""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4,
                            topMargin=40, bottomMargin=40,
                            leftMargin=50, rightMargin=50)
    styles = _get_project_styles()
    elements = []

    # Header
    _build_header(elements, styles)

    # Title
    elements.append(Paragraph("Workflow Status Report", styles['title']))
    elements.append(Paragraph(
        f"Reference: {event.reference_id} &nbsp;|&nbsp; Current Status: {event.status.value.replace('_', ' ')}",
        styles['subtitle']
    ))
    elements.append(Spacer(1, 8))

    # Event Summary
    elements.append(Paragraph("Event Summary", styles['section']))
    summary_data = [
        ["Event Title", event.title],
        ["Event Type", event.event_type],
        ["Event Date", event.event_date.strftime('%B %d, %Y')],
        ["Current Status", event.status.value.replace('_', ' ')],
    ]
    if event.creator:
        summary_data.append(["Submitted By", event.creator.full_name or event.creator.username])
    else:
        summary_data.append(["Submitted By", "Deleted User"])
    elements.append(_build_table(summary_data))
    elements.append(Spacer(1, 12))

    # Timeline View
    elements.append(Paragraph("Approval Timeline", styles['section']))

    # Build timeline steps
    timeline_steps = [
        {
            'stage': 'Event Submitted',
            'status': 'Completed',
            'detail': f"Submitted on {event.created_at.strftime('%B %d, %Y at %I:%M %p') if event.created_at else 'Unknown'}",
            'color': SUCCESS
        }
    ]

    if approvals:
        for approval in approvals:
            timeline_steps.append({
                'stage': f"{approval.level.value} Review",
                'status': approval.decision.value.replace('_', ' '),
                'detail': approval.comments or 'No comments',
                'color': SUCCESS if approval.decision.value == 'Approved' else DANGER
            })

    # Add pending stages based on current status
    from app.models.event import EventStatus
    if event.status in (EventStatus.Pending_Faculty, EventStatus.Pending_Head, EventStatus.Pending_Admin):
        if event.status == EventStatus.Pending_Faculty:
            timeline_steps.append({'stage': 'Faculty Review', 'status': 'Pending', 'detail': 'Awaiting faculty review', 'color': WARNING})
            timeline_steps.append({'stage': 'Dept Head Review', 'status': 'Pending', 'detail': 'Pending', 'color': BORDER_COLOR})
        elif event.status == EventStatus.Pending_Head:
            timeline_steps.append({'stage': 'Faculty Review', 'status': 'Completed', 'detail': 'Forwarded to Department Head', 'color': SUCCESS})
            timeline_steps.append({'stage': 'Dept Head Review', 'status': 'Pending', 'detail': 'Awaiting department head review', 'color': WARNING})
        elif event.status == EventStatus.Pending_Admin:
            timeline_steps.append({'stage': 'Faculty Review', 'status': 'Completed', 'detail': 'Completed', 'color': SUCCESS})
            timeline_steps.append({'stage': 'Dept Head Review', 'status': 'Escalated', 'detail': 'Escalated to Admin', 'color': WARNING})

    if event.status == EventStatus.Approved:
        timeline_steps.append({'stage': 'Final Decision', 'status': 'Approved', 'detail': 'Event has been approved', 'color': SUCCESS})
    elif event.status == EventStatus.Rejected:
        timeline_steps.append({
            'stage': 'Final Decision', 'status': 'Rejected',
            'detail': event.rejection_reason or 'No reason provided', 'color': DANGER
        })

    # Render timeline as table
    timeline_data = [["Stage", "Status", "Details"]]
    for step in timeline_steps:
        timeline_data.append([step['stage'], step['status'], step['detail']])

    tt = Table(timeline_data, colWidths=[140, 100, 240])
    tt.setStyle(TableStyle([
        # Header row
        ('BACKGROUND', (0, 0), (-1, 0), PRIMARY),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        # Body
        ('GRID', (0, 0), (-1, -1), 0.5, BORDER_COLOR),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('PADDING', (0, 0), (-1, -1), 8),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, BG_LIGHT]),
    ]))
    elements.append(tt)

    # Footer
    _build_footer_text(elements, styles)

    doc.build(elements)
    buffer.seek(0)
    return buffer
