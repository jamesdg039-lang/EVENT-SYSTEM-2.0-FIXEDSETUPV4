[app]
title = Genshin Event
package.name = genshinevent
package.domain = org.psulingayen

source.dir = .
source.include_exts = py,png,jpg,jpeg,sql,txt,ttf
source.exclude_dirs = .git,.github,__pycache__,.buildozer,bin

version = 2.0.0
requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.permissions = INTERNET,ACCESS_NETWORK_STATE
android.api = 33
android.build_tools_version = 35.0.0
android.ndk = 25c
android.minapi = 21
android.archs = arm64-v8a
android.accept_sdk_license = True
android.skip_update = False

p4a.bootstrap = sdl2

[buildozer]
log_level = 2
warn_on_root = 1
