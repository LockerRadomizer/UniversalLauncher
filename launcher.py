#!/usr/bin/env python3

import sys
import subprocess

from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QMessageBox
)


class AppLauncher(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("🚀 Universal App Launcher")
        self.resize(400, 300)

        layout = QVBoxLayout()

        title = QLabel("🚀 Universal App Launcher")
        layout.addWidget(title)

        apps = {
            "📋 UniversalChecklistPro": [
                "python3",
                "/home/creationsofspace/UniversalChecklistPro/main.py"
            ],

            "🛠 UniversalToolkit": [
                "/home/creationsofspace/UniversalToolkit_v0.3/dist/main"
            ],

            "🧮 UniversalCalculator": [
                "/usr/local/bin/Calculator"
            ]
        }

        for name, command in apps.items():
            btn = QPushButton(name)

            btn.clicked.connect(
                lambda checked=False, cmd=command:
                self.launch_app(cmd)
            )

            layout.addWidget(btn)

        self.setLayout(layout)

    def launch_app(self, command):
        try:
            subprocess.Popen(command)
        except Exception as e:
            QMessageBox.critical(
                self,
                "Launch Error",
                str(e)
            )


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = AppLauncher()
    window.show()

    sys.exit(app.exec_())