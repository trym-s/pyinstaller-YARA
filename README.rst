#bootloader'ı tekrar buildlemek için pyinstaller/botloader dizininde

python waf distclean
python waf configure
python waf all

- yeni pyinstaller ile .exe buildi için:
pyinstaller/ dizininde ---
python -m PyInstaller "\dir\to....[appName].spec" (.spec dosyasının dir'i.)
python -m PyInstaller "C:\Users\ravel\OneDrive\Desktop\zip\home\vlhn\dev\new\health-check-poc\DPHealthCheck.spec" // örnek.

.exenin oluşacağı dir:  pyinstaller/[appName]/dist/[appName].exe

ÖNEMLİ:.exe'yi çalıştırırken .dll hatası: _internal dizinindeki tüm ögelerin hepsini [appName].exe'nin olduğu dizine alın.
