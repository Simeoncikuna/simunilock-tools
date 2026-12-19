#!/usr/bin/env python3
import sys, os, json
from pathlib import Path
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QTextEdit, QGroupBox, QScrollArea
)

from core.adb import ADB
from core.fastboot import Fastboot
from core.mtk import MTK
from core.edl import EDL
from core.security import Security
from core.ios import IOS

class SimunilockWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simunilock tools v3.0")
        self.setGeometry(50, 50, 700, 820)

        self.adb = ADB()
        self.fastboot = Fastboot()
        self.mtk = MTK()
        self.edl = EDL()
        self.security = Security()
        self.ios = IOS()

        main_layout = QVBoxLayout()
        title = QLabel("Simunilock tools")
        title.setStyleSheet("font-size: 22px; font-weight: bold;")
        main_layout.addWidget(title)

        self.log = QTextEdit()
        self.log.setReadOnly(True)
        self.log.setMaximumHeight(180)
        main_layout.addWidget(self.log)

        grp_detect = QGroupBox("Detection")
        l = QVBoxLayout()
        self.add_btn(l, "Detecter ADB", self.detect_adb)
        self.add_btn(l, "Detecter Fastboot", self.detect_fastboot)
        self.add_btn(l, "MTK - printgpt", self.mtk_printgpt)
        self.add_btn(l, "EDL - printgpt", self.edl_printgpt)
        grp_detect.setLayout(l)
        main_layout.addWidget(grp_detect)

        grp_boot = QGroupBox("Bootloader (Fastboot)")
        l = QVBoxLayout()
        self.add_btn(l, "Unlock Bootloader (flashing unlock)", self.unlock_bootloader)
        self.add_btn(l, "Unlock Critical", self.unlock_critical)
        self.add_btn(l, "OEM Unlock", self.oem_unlock)
        self.add_btn(l, "Getvar product", self.getvar_product)
        grp_boot.setLayout(l)
        main_layout.addWidget(grp_boot)

        grp_frp = QGroupBox("FRP / Comptes / MDM")
        l = QVBoxLayout()
        self.add_btn(l, "Activer ADB automatique", self.enable_adb)
        self.add_btn(l, "FRP Bypass Google/ID (ADB)", self.frp_bypass_adb)
        self.add_btn(l, "Bypass KG/MDM Samsung", self.bypass_kg_samsung)
        self.add_btn(l, "Bypass MDM Transsion", self.bypass_mdm_transsion)
        self.add_btn(l, "MTK FRP Bypass (e frp/userdata/metadata)", self.mtk_frp_bypass)
        self.add_btn(l, "EDL Erase FRP", self.edl_erase_frp)
        grp_frp.setLayout(l)
        main_layout.addWidget(grp_frp)

        grp_qr = QGroupBox("QR Code Device Owner")
        l = QVBoxLayout()
        self.add_btn(l, "Afficher JSON QR", self.show_qr_json)
        self.add_btn(l, "Ouvrir image QR", self.open_qr_image)
        grp_qr.setLayout(l)
        main_layout.addWidget(grp_qr)


        grp_ios = QGroupBox("iOS (iPhone / iPad)")
        l = QVBoxLayout()
        self.add_btn(l, "Infos iPhone (ideviceinfo)", self.ios_info)
        self.add_btn(l, "Enlever 'iPhone indisponible' (IPSW)", self.ios_remove_unavailable)
        self.add_btn(l, "Bypass iCloud (tr4mpass)", self.ios_bypass_icloud)
        self.add_btn(l, "Flash Firmware IPSW (idevicerestore)", self.ios_flash_firmware)
        grp_ios.setLayout(l)
        main_layout.addWidget(grp_ios)

        container = QWidget()
        container.setLayout(main_layout)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(container)
        outer = QVBoxLayout()
        outer.addWidget(scroll)
        self.setLayout(outer)

    def add_btn(self, layout, text, callback):
        b = QPushButton(text)
        b.clicked.connect(callback)
        layout.addWidget(b)

    def log_msg(self, m):
        self.log.append("[>] " + str(m))

    def detect_adb(self):
        self.log_msg("Recherche ADB...")
        self.log_msg("ADB: " + str(self.adb.devices()))

    def detect_fastboot(self):
        self.log_msg("Recherche Fastboot...")
        self.log_msg("Fastboot: " + str(self.fastboot.devices()))

    def mtk_printgpt(self):
        self.log_msg("MTK printgpt...")
        self.log_msg(str(self.mtk.printgpt())[:200])

    def edl_printgpt(self):
        self.log_msg("EDL printgpt...")
        self.log_msg(str(self.edl.printgpt())[:200])

    def unlock_bootloader(self):
        self.log_msg("fastboot flashing unlock...")
        self.log_msg(str(self.fastboot.unlock_bootloader()))

    def unlock_critical(self):
        self.log_msg("fastboot flashing unlock_critical...")
        self.log_msg(str(self.fastboot.unlock_critical()))

    def oem_unlock(self):
        self.log_msg("fastboot oem unlock...")
        self.log_msg(str(self.fastboot.oem_unlock()))

    def getvar_product(self):
        self.log_msg("fastboot getvar product...")
        self.log_msg(str(self.fastboot.getvar("product")))

    def enable_adb(self):
        self.log_msg("Activation ADB...")
        self.log_msg(str(self.security.enable_adb()))

    def frp_bypass_adb(self):
        self.log_msg("FRP Bypass via ADB...")
        cmds = [
            "settings put global setup_wizard_has_run 1",
            "settings put secure user_setup_complete 1",
            "content insert --uri content://settings/secure --bind name:s:DEVICE_PROVISIONED --bind value:i:1",
            "content insert --uri content://settings/secure --bind name:s:user_setup_complete --bind value:i:1",
            "am start -c android.intent.category.HOME -a android.intent.action.MAIN"
        ]
        for c in cmds:
            self.log_msg(c + " -> " + str(self.adb.shell(c)))

    def bypass_kg_samsung(self):
        self.log_msg("Bypass KG/MDM Samsung...")
        r = self.security.bypass_kg_mdm_samsung()
        self.log_msg("Termine: " + str(len(r)) + " commandes")

    def bypass_mdm_transsion(self):
        self.log_msg("Bypass MDM Transsion...")
        r = self.security.bypass_mdm_transsion()
        self.log_msg("Termine: " + str(len(r)) + " commandes")

    def mtk_frp_bypass(self):
        self.log_msg("MTK FRP Bypass...")
        self.log_msg(str(self.mtk.frp_bypass())[:200])

    def edl_erase_frp(self):
        self.log_msg("EDL erase FRP...")
        self.log_msg(str(self.edl.erase_frp())[:200])

    def show_qr_json(self):
        p = Path(os.path.expanduser("~/irsimeon/qr_payload.json"))
        if p.exists():
            self.log_msg("JSON QR:")
            self.log_msg(p.read_text())
        else:
            self.log_msg("qr_payload.json introuvable")

    def open_qr_image(self):
        p = Path(os.path.expanduser("~/irsimeon/ir_simeon_qr.png"))
        if p.exists():
            os.system("xdg-open " + str(p) + " &")
            self.log_msg("QR ouvert")
        else:
            self.log_msg("Image QR introuvable")


    def ios_info(self):
        self.log_msg("Infos iPhone...")
        self.log_msg(str(self.ios.idevice_info()))

    def ios_remove_unavailable(self):
        self.log_msg("Mode indisponible : entre le chemin de l'IPSW...")
        from PyQt5.QtWidgets import QInputDialog
        ipsw, ok = QInputDialog.getText(self, "IPSW", "Chemin du fichier IPSW :")
        if ok and ipsw:
            self.log_msg("Restauration en cours (patientez)...")
            self.log_msg(str(self.ios.remove_unavailable(ipsw))[:300])

    def ios_bypass_icloud(self):
        self.log_msg("Bypass iCloud via tr4mpass...")
        self.log_msg(str(self.ios.bypass_icloud())[:300])

    def ios_flash_firmware(self):
        self.log_msg("Flash firmware IPSW...")
        from PyQt5.QtWidgets import QInputDialog
        ipsw, ok = QInputDialog.getText(self, "Firmware IPSW", "Chemin du fichier IPSW :")
        if ok and ipsw:
            self.log_msg("Flash en cours (patientez)...")
            self.log_msg(str(self.ios.restore_firmware(ipsw))[:300])

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = SimunilockWindow()
    w.show()
    sys.exit(app.exec_())
