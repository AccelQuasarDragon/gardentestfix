[app]
title = gardentest
package.name = gardentest
package.domain = org.test
source.dir = .
source.include_exts = py
version = 0.1
requirements = python3,kivy,kivy-garden.matplotlib,matplotlib,numpy,setuptools
android.permissions = INTERNET
android.api = 33
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True
android.allow_backup = True
fullscreen = 0
orientation = portrait

[buildozer]
log_level = 2
warn_on_root = 1
