import requests
import paramiko
import socket

class ApplianceAuditor:
    def __init__(self, config):
        self.targets = config.get('targets', [])
        self.settings = config.get('settings', {})
        self.results = []

    def check_zyxel_creds(self, host, port):
        """Checks for CVE-2020-29583: Hardcoded zyfwp account."""
        # This check attempts an SSH connection with known static creds
        # Note: In production, use limited probes to avoid lockout policies
        try:
            client = paramiko.SSHClient()
            client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            client.connect(host, port=22, username='zyfwp', password='PrOw!aN_bOaRd', timeout=self.settings.get('timeout', 5))
            client.close()
            return {"vulnerability": "CVE-2020-29583", "status": "VULNERABLE", "detail": "Hardcoded zyfwp account accessible."}
        except Exception:
            return {"vulnerability": "CVE-2020-29583", "status": "SECURE", "detail": "SSH authentication failed or timed out."}

    def check_zoho_artifacts(self, host, port):
        """Checks for Zoho ManageEngine exploitation artifacts (CVE-2019-8394 / CVE-2020-10189)."""
        url = f"https://{host}:{port}/isv/FileUploadServlet" # Example path for CVE-2019-8394
        try:
            resp = requests.get(url, timeout=self.settings.get('timeout', 5), verify=False)
            if resp.status_code == 200:
                return {"vulnerability": "CVE-2019-8394", "status": "POTENTIAL", "detail": "FileUploadServlet endpoint is reachable."}
            return {"vulnerability": "CVE-2019-8394", "status": "SECURE", "detail": "Endpoint not found."}
        except Exception as e:
            return {"vulnerability": "CVE-2019-8394", "status": "ERROR", "detail": str(e)}

    def run_all(self):
        for target in self.targets:
            host = target['host']
            t_type = target['type']
            if t_type == 'zyxel':
                res = self.check_zyxel_creds(host, target.get('port', 22))
            elif t_type == 'zoho_sdp':
                res = self.check_zoho_artifacts(host, target.get('port', 8080))
            else:
                res = {"status": "SKIPPED", "detail": "Unknown appliance type"}
            
            self.results.append({"host": host, "type": t_type, **res})
        return self.results