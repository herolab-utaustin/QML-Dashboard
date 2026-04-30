#!/usr/bin/env python3
"""
Transparent Heads Up Display Class to visually display robot telemetry data to the human user.
Updates QT Widgets using rospy subscriber callbacks.
"""
# Copyright (C) 2022 The Qt Company Ltd.
# SPDX-License-Identifier: LicenseRef-Qt-Commercial OR BSD-3-Clause
from __future__ import annotations

import sys

from PySide6.QtCore import QObject, Slot
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine, QmlElement
from PySide6.QtQuickControls2 import QQuickStyle
import app_setup


# To be used on the @QmlElement decorator
# (QML_IMPORT_MINOR_VERSION is optional)
QML_IMPORT_NAME = "io.qt.textproperties"
QML_IMPORT_MAJOR_VERSION = 1
    

if __name__ == '__main__':
    app = QGuiApplication(sys.argv)
    # QQuickStyle.setStyle("Material")
    engine = QQmlApplicationEngine()
    # Add the current directory to the import paths and load the main module.
    #engine.addImportPath(sys.path[0])
    engine.addImportPath("/home/herolab/QML-Dashboard/imports")
    engine.addImportPath("/home/herolab/QML-Dashboard")
    engine.addImportPath("/home/herolab/QML-Dashboard/mainui")
    engine.addImportPath("/home/herolab/QML-Dashboard/apps")
    paths = engine.importPathList()
    print("Current QML Import Paths:", paths)
    # engine.loadFromModule("QmlIntegration", "Main")
    engine.load("/home/herolab/QML-Dashboard/Main.qml")

    if not engine.rootObjects():
        sys.exit(-1)

    exit_code = app.exec()
    del engine
    sys.exit(exit_code)