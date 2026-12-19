import subprocess

class Fastboot:
    def __init__(self, fastboot_path="fastboot"):
        self.fastboot_path = fastboot_path

    def devices(self):
        """Retourne la liste des appareils en mode Fastboot."""
        try:
            result = subprocess.run(
                [self.fastboot_path, "devices"],
                capture_output=True, text=True, timeout=15
            )
            lines = result.stdout.strip().splitlines()
            devices = []
            for line in lines:
                if "\t" in line:
                    serial, mode = line.split("\t")
                    devices.append({"serial": serial, "mode": mode})
            return devices
        except Exception as e:
            return {"error": str(e)}

    def unlock_bootloader(self, serial=None):
        """Tente de déverrouiller le bootloader."""
        cmd = [self.fastboot_path]
        if serial:
            cmd += ["-s", serial]
        cmd += ["flashing", "unlock"]
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            return result.stdout.strip()
        except Exception as e:
            return {"error": str(e)}

    def unlock_critical(self, serial=None):
        """Déverrouille les partitions critiques."""
        cmd = [self.fastboot_path]
        if serial:
            cmd += ["-s", serial]
        cmd += ["flashing", "unlock_critical"]
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            return result.stdout.strip()
        except Exception as e:
            return {"error": str(e)}

    def oem_unlock(self, serial=None):
        """Déverrouillage générique via oem unlock."""
        cmd = [self.fastboot_path]
        if serial:
            cmd += ["-s", serial]
        cmd += ["oem", "unlock"]
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            return result.stdout.strip()
        except Exception as e:
            return {"error": str(e)}

    def getvar(self, var, serial=None):
        """Récupère une variable Fastboot (ex: product, unlocked)."""
        cmd = [self.fastboot_path]
        if serial:
            cmd += ["-s", serial]
        cmd += ["getvar", var]
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
            return result.stderr.strip()
        except Exception as e:
            return {"error": str(e)}
