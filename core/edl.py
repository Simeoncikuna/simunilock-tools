import subprocess

class EDL:
    def __init__(self, edl_path="edl"):
        self.edl_path = edl_path

    def _run(self, args, timeout=120):
        """Exécute une commande EDL."""
        cmd = [self.edl_path] + args
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
            return result.stdout.strip()
        except Exception as e:
            return {"error": str(e)}

    def printgpt(self):
        """Affiche la table des partitions (test de connexion EDL)."""
        return self._run(["printgpt"])

    def reset(self):
        """Redémarre le téléphone."""
        return self._run(["reset"])

    def erase_frp(self):
        """Efface la partition FRP."""
        return self._run(["erase", "frp"])

    def read_partition(self, partition, output_file):
        """Lit une partition et la sauvegarde dans un fichier."""
        return self._run(["r", partition, output_file])

    def write_partition(self, partition, input_file):
        """Écrit une partition depuis un fichier."""
        return self._run(["w", partition, input_file])
