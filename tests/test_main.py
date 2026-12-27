import pytest
from unittest.mock import MagicMock, patch
from src.core import ApplianceAuditor

def test_auditor_init():
    config = {"targets": [{"host": "1.1.1.1", "type": "zyxel"}]}
    auditor = ApplianceAuditor(config)
    assert len(auditor.targets) == 1

@patch("paramiko.SSHClient")
def test_zyxel_vulnerability_detection(mock_ssh):
    # Mock successful SSH connection (implies vulnerable)
    mock_instance = mock_ssh.return_value
    mock_instance.connect.return_value = None
    
    config = {"targets": [], "settings": {"timeout": 1}}
    auditor = ApplianceAuditor(config)
    result = auditor.check_zyxel_creds("1.1.1.1", 22)
    
    assert result["status"] == "VULNERABLE"
    assert "zyfwp" in result["detail"]