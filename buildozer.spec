[app]
SolarApp
# (str) Title of your application
title = Calculadora Solar

# (str) Package name (no espacios)
package.name = calculadora_solar

# (str) Package domain (needed for android/ios packaging)
package.domain = org.ucc

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,txt

# (str) Application versioning
version = 0.1

# (list) Application requirements
# agrega aquí otras librerías que uses, por ejemplo 'requests' si las necesitas
requirements =  python3,kivy,cython==0.29.33

# (list) Supported orientations
orientation = portrait

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (list) The Android archs to build for
android.archs = arm64-v8a, armeabi-v7a

# (int) Target Android API (compile SDK). Ajustable según build-tools disponibles.
android.api = 33

# (int) Minimum API your APK will support.
android.minapi = 21

# (str) Android NDK version to use (leave empty to let p4a choose / download)
android.ndk = 25b

# (list) Permissions the app will request
android.permissions = INTERNET

# (str) Android entry point, default is ok for Kivy-based app
# android.entrypoint = org.kivy.android.PythonActivity

# (str) Supported formats for debug/release artifact
android.debug_artifact = apk
# android.release_artifact = aab

# (str) p4a.branch, p4a.fork, etc can be left default in most cases
# p4a.branch = master

[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug)
log_level = 2

# (int) Display warning if buildozer is run as root (0 = False, 1 = True)
warn_on_root = 1

# (str) Path to build artifact storage, relative to spec file
# build_dir = ./.buildozer

# (str) Path to build output (apk, aab) storage
# bin_dir = ./bin
android.ndk_path = /home/kevin/.buildozer/android/platform/android-ndk-r25b

#Para imagen 
source.include_exts = py,png,jpg,kv,txt

