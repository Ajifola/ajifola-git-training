
import subprocess
import sys

def test_login_message():
    result = subprocess.run(
        [sys.executable, "login.py"],
        capture_output=True,
        text=True
    )

    assert result.stdout.strip() == "Welcome to Ajifola Login"
    assert result.returncode == 0
