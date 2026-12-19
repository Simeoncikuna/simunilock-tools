import subprocess
import json
import os

class ADB:
    def __init__(self, adb_path="adb"):
        self.adb_path = adb_path

    def devices(self):
        """Retourne la liste des appareils connectés en mode ADB."""
        try:
            result = subprocess.run(
                [self.adb_path, "devices"],
                capture_output=True, text=True, timeout=15
            )
            lines = result.stdout.strip().splitlines()[1:]
            devices = []
            for line in lines:
                if "\t" in line:
                    serial, state = line.split("\t")
                    devices.append({"serial": serial, "state": state})
            return devices
        except Exception as e:
            return {"error": str(e)}

    def shell(self, command, serial=None):
        """Exécute une commande shell ADB sur l'appareil."""
        cmd = [self.adb_path]
        if serial:
            cmd += ["-s", serial]
        cmd += ["shell", command]
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
            return result.stdout.strip()
        except Exception as e:
            return {"error": str(e)}

    def wait_for_device(self, timeout=40):
        """Attend qu'un appareil autorisé apparaisse."""
        try:
            result = subprocess.run(
                [self.adb_path, "wait-for-device"],
                capture_output=True, text=True, timeout=timeout
            )
            return "device"
        except subprocess.TimeoutExpired:
            return "timeout"
        except Exception as e:
            return {"error": str(e)}
