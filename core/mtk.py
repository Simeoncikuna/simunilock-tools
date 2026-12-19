import subprocess
import os

class MTK:
    def __init__(self, mtk_path=None):
        if mtk_path is None:
            self.mtk_path = os.path.expanduser("~/mtkclient/mtk.py")
        else:
            self.mtk_path = mtk_path

    def _run(self, args, timeout=120):
        """Exécute une commande mtkclient."""
        cmd = ["python3", self.mtk_path] + args
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
            return result.stdout.strip()
        except Exception as e:
            return {"error": str(e)}

    def printgpt(self):
        """Affiche la table des partitions (test de connexion BROM)."""
        return self._run(["printgpt"])

    def erase_frp(self):
        """Efface la partition FRP."""
        return self._run(["e", "frp"])

    def erase_userdata(self):
        """Efface la partition userdata (efface toutes les données)."""
        return self._run(["e", "userdata"])

    def erase_metadata(self):
        """Efface la partition metadata."""
        return self._run(["e", "metadata"])

    def reset(self):
        """Redémarre le téléphone."""
        return self._run(["reset"])

    def frp_bypass(self):
        """Enchaîne les commandes pour contourner le FRP."""
        return self._run(["e", "frp", "userdata", "metadata"])
