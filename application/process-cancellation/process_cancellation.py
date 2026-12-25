import os
import signal
import subprocess


def launch(argv):
    if not isinstance(argv, (list, tuple)) or not argv:
        raise ValueError("Pass a nonempty argument list")
    return subprocess.Popen(argv, start_new_session=os.name != 'nt')


def cancel(process, timeout=10):
    if process.poll() is not None:
        return process.returncode
    if os.name == 'nt':
        result = subprocess.run(
            ['taskkill.exe', '/T', '/F', '/PID', str(process.pid)],
            capture_output=True, timeout=timeout, creationflags=subprocess.CREATE_NO_WINDOW
        )
        if result.returncode and process.poll() is None:
            result.check_returncode()
    else:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    return process.wait(timeout=timeout)
