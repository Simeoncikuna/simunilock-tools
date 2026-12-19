import subprocess

class Security:
    def __init__(self, adb_path="adb"):
        self.adb_path = adb_path

    def _adb(self, args, timeout=30):
        cmd = [self.adb_path] + args
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
            return result.stdout.strip()
        except Exception as e:
            return {"error": str(e)}

    def bypass_kg_mdm_samsung(self):
        """Contourne Knox Guard et MDM sur Samsung."""
        commands = [
            ["shell", "settings", "put", "global", "device_provisioned", "0"],
            ["shell", "settings", "put", "secure", "user_setup_complete", "0"],
            ["shell", "appops", "set", "com.samsung.android.kgclient", "START_FOREGROUND", "deny"],
            ["shell", "appops", "set", "com.samsung.android.kgclient", "WAKE_LOCK", "deny"],
            ["shell", "appops", "set", "com.sec.enterprise.knox.cloudmdm.smdms", "START_FOREGROUND", "deny"],
            ["shell", "appops", "set", "com.sec.enterprise.knox.cloudmdm.smdms", "WAKE_LOCK", "deny"],
            ["shell", "pm", "disable-user", "--user", "0", "com.samsung.android.kgclient"],
            ["shell", "pm", "uninstall", "--user", "0", "com.samsung.android.kgclient"],
            ["shell", "settings", "put", "global", "device_provisioned", "1"],
            ["shell", "settings", "put", "secure", "user_setup_complete", "1"],
            ["reboot"]
        ]
        results = []
        for c in commands:
            results.append(self._adb(c))
        return results

    def bypass_mdm_transsion(self):
        """Désactive MDM sur Transsion (itel, Tecno, Infinix)."""
        packages = [
            "com.transsion.systemupdate",
            "com.transsion.overlaysuw",
            "com.transsion.mdm",
            "com.transsion.phonemaster"
        ]
        results = []
        for pkg in packages:
            results.append(self._adb(["shell", "pm", "uninstall", "--user", "0", pkg]))
        return results

    def enable_adb(self):
        """Active le débogage USB via ADB."""
        return self._adb(["shell", "settings", "put", "global", "adb_enabled", "1"])
