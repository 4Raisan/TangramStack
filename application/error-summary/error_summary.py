def explain(error, *, wifi=False):
    if getattr(error, 'winerror', None) == 1062:
        if wifi:
            return 'Wi-Fi unavailable', 'Check whether the WLAN AutoConfig service is running.'
        return 'Service stopped', 'Check the required Windows service and try again.'
    if isinstance(error, PermissionError):
        return 'Access denied', 'Check that your account can access this resource.'
    if isinstance(error, TimeoutError):
        return 'Request timed out', 'Check your connection and try again.'
    if isinstance(error, FileNotFoundError):
        return 'File unavailable', 'Choose an existing file and try again.'
    return 'Action failed', 'Try again or contact support if the problem continues.'
