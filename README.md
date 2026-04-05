# make-adb-simple
```
                 _                        _ _               _                 _      
 _ __ ___   __ _| | _____        __ _  __| | |__        ___(_)_ __ ___  _ __ | | ___ 
| '_ ` _ \ / _` | |/ / _ \_____ / _` |/ _` | '_ \ _____/ __| | '_ ` _ \| '_ \| |/ _ \
| | | | | | (_| |   <  __/_____| (_| | (_| | |_) |_____\__ \ | | | | | | |_) | |  __/
|_| |_| |_|\__,_|_|\_\___|      \__,_|\__,_|_.__/      |___/_|_| |_| |_| .__/|_|\___|  
                                                                       |_|      
    simple script for auto root / easy wireless / usb control with some interface                                                                         
```

# WARNINGS
 > I am not responsible for any damage to your device. Use at your own risk.
> 
 > Fastboot (.img) feature is experimental and not fully tested.
> 
 > Auto-root feature (.zip) WILL NOT WORK WITHOUT TWRP RECOVERY (3.x.x+ versions - tested on 3.7.0_9-0)

## Reminders
 > This script was made without any serious intentions 
> 
 > This script works on termux (cli a little bit buggy, but that alright. usb connect will not work, also does not work with otg usb cabel because adb has no support for it)
> 
 > Auto-root works only in USB connect mode 

## Requirements
- Python 3.x
- ADB (Android Debug Bridge)
- TWRP Recovery (for auto-root .zip feature)
- Fastboot (for auto-root .img feature)

## Installation
1. Clone the repo or download ZIP
2. Install Python 3.x (make sure to check "Add Python to PATH" on Windows)
3. Open terminal / cmd in the folder
4. Run the script: `python makeadbsimple.py`
5. Done

## Guide from the script (EN, RU)

### -------------------------------------------------------------------------------------* Wireless Connect Guide

EN: WARNING: this guide may not work on android 10 or earlier. If you have android 10 or earlier - search up for the adb tcpip command method. The steps for this method are on the official Android Developers page (https://developer.android.com/tools/adb?hl=en)

RU: ВНИМАНИЕ: этот гайд может не работать на Android 10 и ниже. Если у вас Android 10 или ниже — поищите метод с командой adb tcpip. Шаги для этого метода есть на официальной странице Android Developers (https://developer.android.com/tools/adb?hl=ru)

EN: Wireless connect allows you to control your Android device over Wi-Fi using ADB. How to enable:

For example, we will enable it on Google Pixel phone:
1) Open the Settings app;
2) Tap About phone;
3) Tap Build number;
4) Tap the Build number option seven times until you see the message "You are now a developer.";
5) Connect your computer and Android phone to the same WI-FI network;
6) Now you can go to Settings > System and open Developer options (or just search for Developer options or something like that in the search bar);
7) Turn on the toggle next to Wireless debugging;
8) Choose Allow when you see the popup (if it popups). Now, you can see the ip thingy below wireless debugging thingy. If you using this script for the first time - put your "ip" (xxx.xxx.x.x:xxxx)

RU: Wireless connect позволяет управлять Android устройством по Wi-Fi через ADB. Как включить:

1) Откройте Настройки;
2) Нажмите "О телефоне";
3) Нажмите "Номер сборки" 7 раз пока не появится сообщение "Вы стали разработчиком";
4) Подключите компьютер и телефон к одной Wi-Fi сети;
5) Перейдите в Настройки > Система > Для разработчиков (или найдите через поиск);
6) Включите "Беспроводная отладка";
7) Нажмите "Разрешить" если появится окно. Ниже увидите IP адрес. Если используете скрипт первый раз — введите ваш "ip" (xxx.xxx.x.x:xxxx)

---

### -------------------------------------------------------------------------------------* USB Connect Guide

EN: USB connect allows you to control your Android device directly via a USB cable. How to enable:

1) Enable Developer options (same steps as in Wireless connect guide);
2) Go to Developer options and enable USB debugging;
3) Connect your phone to the computer via USB cable;
4) Allow USB debugging on your phone when the popup appears;
5) Now you can use this script to control your device.

RU: USB connect позволяет управлять Android устройством напрямую через USB кабель. Как включить:

1) Включите режим разработчика (те же шаги что и в гайде Wireless connect);
2) Перейдите в Для разработчиков и включите Отладку по USB;
3) Подключите телефон к компьютеру через USB кабель;
4) Разрешите отладку по USB на телефоне когда появится окно;
5) Теперь можно использовать скрипт для управления устройством.

---

### Auto-root

EN: Auto root will automatically flash your device with the file you specify. You will need to provide the full path to your file (Magisk.zip, boot.img, KernelSU.zip, etc.)

Example Linux: /home/user/Downloads/Magisk-v26.1.zip

Example Windows: C:\Users\YourName\Downloads\Magisk-v26.1.zip (this is an EXAMPLE, you need to check the full path by yourself)

WARNING: This will reboot your device into TWRP recovery. Make sure TWRP is installed.

RU: Авторут автоматически прошьёт ваше устройство указанным файлом. Вам нужно будет указать полный путь до файла (Magisk.zip, boot.img, KernelSU.zip и т.д.)

Пример Линукс: /home/user/Downloads/Magisk-v26.1.zip

Пример Виндовс: C:\Users\YourName\Downloads\Magisk-v26.1.zip (это ПРИМЕР, вам нужно самим ввести точный путь до файла)

ВНИМАНИЕ: Это перезагрузит устройство в TWRP recovery. Убедитесь что TWRP установлен.

## How does it work?

This script uses ADB (Android Debug Bridge) to communicate with your Android device.
ADB is included in the repo for Windows users. Linux users need to install it manually.
The script sends ADB commands to your device via USB or Wi-Fi and provides a simple CLI interface to control it.
Auto-root feature reboots your device into TWRP recovery and flashes the specified .zip file via ADB, or flashes .img via fastboot.