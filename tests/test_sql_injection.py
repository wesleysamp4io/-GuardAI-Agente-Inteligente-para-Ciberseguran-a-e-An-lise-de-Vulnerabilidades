import sys
from pathlib import Path

APPSEC = Path(__file__).resolve().parents[1] / "appsec-lab"
sys.path.insert(0, str(APPSEC))

from app import create_app as secure_app  # noqa: E402
from app_vulneravel import create_app as vulnerable_app  # noqa: E402

PAYLOAD = "' OR 1=1 -- "


def test_vulnerable_login_accepts_injected_input(tmp_path):
    client = vulnerable_app(tmp_path / "vuln.db").test_client()
    response = client.post("/login", data={"username": PAYLOAD, "password": "wrong"})
    assert response.status_code == 200


def test_secure_login_rejects_same_input(tmp_path):
    client = secure_app(tmp_path / "secure.db").test_client()
    response = client.post("/login", data={"username": PAYLOAD, "password": "wrong"})
    assert response.status_code == 401


def test_secure_login_accepts_valid_lab_credentials(tmp_path):
    client = secure_app(tmp_path / "valid.db").test_client()
    response = client.post("/login", data={"username": "aluno", "password": "dio123"})
    assert response.status_code == 200
