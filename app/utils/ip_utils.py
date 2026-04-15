"""
IP Utilities - Phase 7
Provides helper functions for capturing real client IP addresses in production.
Specifically handles proxy headers from Vercel and Render.
"""

def get_client_ip(request):
    """
    Capture the real client IP address.
    Checks X-Forwarded-For (Vercel/Render) -> X-Real-IP -> request.remote_addr.
    """
    try:
        # X-Forwarded-For can contain a list of IPs: "client, proxy1, proxy2"
        # The first one is the original client.
        header_x_forwarded_for = request.headers.get('X-Forwarded-For')
        if header_x_forwarded_for:
            # Take the first IP in the list
            return header_x_forwarded_for.split(',')[0].strip()

        # Fallback to X-Real-IP
        header_x_real_ip = request.headers.get('X-Real-IP')
        if header_x_real_ip:
            return header_x_real_ip.strip()

        # Final fallback to standard remote address
        return request.remote_addr
    except Exception:
        # Graceful fallback for any unexpected issues
        return getattr(request, 'remote_addr', '0.0.0.0')
