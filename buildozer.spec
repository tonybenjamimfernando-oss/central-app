[app]

title = Central App
package.name = centralapp
package.domain = org.centralapp

source.dir = .
source.include_exts = py,json,png,jpg,kv

version = 1.0

requirements = python3,kivy

orientation = portrait

fullscreen = 0

android.archs = arm64-v8a

android.api = 31
android.minapi = 23

[buildozer]

log_level = 2
warn_on_root = 1
