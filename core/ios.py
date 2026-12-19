import subprocess
import os

class IOS:
    def __init__(self):
        self.home = os.path.expanduser("~")
        self.tr4mpass_dir = os.path.join(self.home, "tr4mpass")

    def idevice_info(self):
        """Affiche les infos de l'iPhone connecté (via libimobiledevice)."""
        try:
            r = subprocess.run(["ideviceinfo"], capture_output=True, text=True, timeout=15)
            return r.stdout.strip()[:300]
        except Exception as e:
            return {"error": str(e)}

    def restore_firmware(self, ipsw_path):
        """Restaure un firmware IPSW (enlève 'iPhone indisponible')."""
        try:
            r = subprocess.run(
                ["idevicerestore", "-e", ipsw_path],
                capture_output=True, text=True, timeout=1800
            )
            return r.stdout.strip()[-500:]
        except Exception as e:
            return {"error": str(e)}

    def bypass_icloud(self):
        """Bypass iCloud via tr4mpass (iPhone 5s à 15 Pro, iOS 12-26.1)."""
        try:
            r = subprocess.run(
                ["python3", "tr4mpass.py"],
                cwd=self.tr4mpass_dir,
                capture_output=True, text=True, timeout=600
            )
            return r.stdout.strip()[-500:]
        except Exception as e:
            return {"error": str(e)}

    def remove_unavailable(self, ipsw_path):
        """Enlève 'iPhone indisponible' sans mise à jour (restaure avec IPSW)."""
        return self.restore_firmware(ipsw_path)
