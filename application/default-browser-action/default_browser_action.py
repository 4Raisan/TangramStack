from urllib.parse import urlsplit
from webbrowser import open as open_browser


def help_action(url, allowed_hosts, opener=open_browser):
    if any(char.isspace() or ord(char) < 32 or char == '\\' for char in url):
        raise ValueError('Expected an encoded URL without whitespace or backslashes')
    parsed = urlsplit(url)
    hosts = {host.lower() for host in allowed_hosts}
    if (parsed.scheme != 'https' or parsed.hostname not in hosts or parsed.username is not None
            or parsed.port not in (None, 443)):
        raise ValueError('Expected HTTPS on an approved host and standard port')

    def open_help():
        return opener(url, new=2)

    return open_help
