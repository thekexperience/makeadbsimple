# ░█▄█░█▀█░█░█░█▀▀░░░░░█▀█░█▀▄░█▀▄░░░░░█▀▀░▀█▀░█▄█░█▀█░█░░░█▀▀░░
# ░█░█░█▀█░█▀▄░█▀▀░▄▄▄░█▀█░█░█░█▀▄░▄▄▄░▀▀█░░█░░█░█░█▀▀░█░░░█▀▀░░
# ░▀░▀░▀░▀░▀░▀░▀▀▀░░░░░▀░▀░▀▀░░▀▀░░░░░░▀▀▀░▀▀▀░▀░▀░▀░░░▀▀▀░▀▀▀░░ simple script for auto root / easy wireless / usb control with some interface
# WARNINGGGGGGGGG - Я НЕ НЕСУ ОТВЕТСТВЕННОСТЬ ЗА ВАШЕ УСТРОЙСТВО / I AM NOT RESPONSIBLE FOR YOUR DEVICE
# REMINDER - AUTO-ROOT FEATURE (.zip) WILL NOT WORK WITHOUT TWRP RECOVERY (3.x.x+ versions - tested on 3.7.0_9-0) / AUTO-ROOT FEATURE (.img) WILL NOT WORK WITHOUT FASTBOOT (.img currently is not tested)
# НАПОМИНАНИЕ - АВТО-РУТ ФИЧА (.zip) НЕ БУДЕТ РАБОТАТЬ БЕЗ TWRP RECOVERY (3.x.x+ версии - тестированно на 3.7.0_9-0) / АВТО-РУТ ФИЧА (.img) НЕ БУДЕТ РАБОТАТЬ БЕЗ FASTBOOT (.img сейчас не протестирован)
# REMINDER 2 - THIS SCRIPT WAS MADE WITHOUT ANY SERIOUS INTENTIONS / ЭТОТ СКРИПТ БЫЛ СДЕЛАН БЕЗ КАКИХ ЛИБО СЕРЬЕЗНЫХ НАМЕРЕНИЙ

import subprocess
import time
import os

# unimportant / неважное  (1)

title = '''
                                                                                
          ▗▖                     ▗▖▗▖               █            ▗▄▖            
          ▐▌                     ▐▌▐▌               ▀            ▝▜▌            
▐█▙█▖ ▟██▖▐▌▟▛  ▟█▙       ▟██▖ ▟█▟▌▐▙█▙      ▗▟██▖ ██  ▐█▙█▖▐▙█▙  ▐▌   ▟█▙      
▐▌█▐▌ ▘▄▟▌▐▙█  ▐▙▄▟▌      ▘▄▟▌▐▛ ▜▌▐▛ ▜▌     ▐▙▄▖▘  █  ▐▌█▐▌▐▛ ▜▌ ▐▌  ▐▙▄▟▌     
▐▌█▐▌▗█▀▜▌▐▛█▖ ▐▛▀▀▘ ██▌ ▗█▀▜▌▐▌ ▐▌▐▌ ▐▌ ██▌  ▀▀█▖  █  ▐▌█▐▌▐▌ ▐▌ ▐▌  ▐▛▀▀▘     
▐▌█▐▌▐▙▄█▌▐▌▝▙ ▝█▄▄▌     ▐▙▄█▌▝█▄█▌▐█▄█▘     ▐▄▄▟▌▗▄█▄▖▐▌█▐▌▐█▄█▘ ▐▙▄ ▝█▄▄▌     
▝▘▀▝▘ ▀▀▝▘▝▘ ▀▘ ▝▀▀       ▀▀▝▘ ▝▀▝▘▝▘▀▘       ▀▀▀ ▝▀▀▀▘▝▘▀▝▘▐▌▀▘   ▀▀  ▝▀▀  
                                                            ▐▌                  
                                                                                
'''

def clear_cls():
    if os.name == 'nt':
        subprocess.run(['cls'])
    else:
        subprocess.run(['clear'])

# menu / меню

def apple_title():
    try:
        clear_cls()
        with open('apple_ascii.txt', 'r') as f:
            print(f.read())
            time.sleep(0.7)
            clear_cls()
        for i in title.split('\n'):
            print(i)
            time.sleep(0.2)
        clear_cls()
    except KeyboardInterrupt:
        clear_cls()
        print('\nExiting...')
        exit()

def menu():
    try:
        while True:
            print(title)
            print('* ///////////////////////////////////////////////////////////////////////////////////////////// *\n')
            print('\n----------[MAIN]-----------\n1. Wireless connect (Before run - check the guide)\n2. USB connect <-- Auto-Root feature is here / (Before run - check the guide)\n----------[BINDS]----------\nCtrl + C - exit\n------------[?]------------\n?. Guide (Type "?" to show / введите "?" чтобы показать\n----------[ADB]------------\n(adb) disconnect all devices - type disconnect-all\n(adb) show all devices - type show-devices\n---------------------------')
            answ = input('Choose one: ').lower()
            dict_c = {
                '1': wireless_connect,
                '2': usb_connect,
                '': clear_cls,
                'disconnect-all': lambda: (clear_cls(), subprocess.run(['adb', 'disconnect'])),
                'show-devices': lambda: (clear_cls(), subprocess.run(['adb', 'devices']))
            }
            if answ in dict_c:
                dict_c[answ]()
            else:
                clear_cls()
                print('Unknown command')
            while answ == '?':
                clear_cls()
                print('-------------------------------------------------------------------------------------* Wireless Connect Guide\n\nEN: WARNING: this guide may not work on android 10 or earlier. If you have android 10 or earlier - search up for the adb tcpip command method. The steps for this method are on the official Android Developers page (https://developer.android.com/tools/adb?hl=en)\n\nRU: ВНИМАНИЕ: этот гайд может не работать на Android 10 и ниже. Если у вас Android 10 или ниже — поищите метод с командой adb tcpip. Шаги для этого метода есть на официальной странице Android Developers (https://developer.android.com/tools/adb?hl=ru).\n\nEN: Wireless connect allows you to control your Android device over Wi-Fi using ADB. How to enable: \n\nFor example, we will enable it on Google Pixel phone:\n1) Open the Settings app;\n2) Tap About phone;\n3) Tap Build number;\n4) Tap the Build number option seven times until you see the message "You are now a developer.";\n5) Connect your computer and Android phone to the same WI-FI network;\n6) Now you can go to Settings > System and open Developer options (or just search for Developer options or something like that in the search bar);\n7) Turn on the toggle next to Wireless debugging;\n8) Choose Allow when you see the popup (if it popups). Now, you can see the ip thingy below wireless debugging thingy. If you using this script for the first time - put your "ip" (xxx.xxx.x.x:xxxx)\n\nRU: Wireless connect позволяет управлять Android устройством по Wi-Fi через ADB. Как включить:\n\n1) Откройте Настройки;\n2) Нажмите "О телефоне";\n3) Нажмите "Номер сборки" 7 раз пока не появится сообщение "Вы стали разработчиком";\n4) Подключите компьютер и телефон к одной Wi-Fi сети;\n5) Перейдите в Настройки > Система > Для разработчиков (или найдите через поиск);\n6) Включите "Беспроводная отладка";\n7) Нажмите "Разрешить" если появится окно. Ниже увидите IP адрес. Если используете скрипт первый раз — введите ваш "ip" (xxx.xxx.x.x:xxxx).\n\n-------------------------------------------------------------------------------------* USB Connect Guide\n\nEN: USB connect allows you to control your Android device directly via a USB cable. How to enable:\n\n1) Enable Developer options (same steps as in Wireless connect guide);\n\n2) Go to Developer options and enable USB debugging;\n\n3) Connect your phone to the computer via USB cable;\n\n4) Allow USB debugging on your phone when the popup appears;\n\n5) Now you can use this script to control your device.\n\nRU: USB connect позволяет управлять Android устройством напрямую через USB кабель. Как включить:\n\n1) Включите режим разработчика (те же шаги что и в гайде Wireless connect);\n\n2) Перейдите в Для разработчиков и включите Отладку по USB;\n\n3) Подключите телефон к компьютеру через USB кабель;\n\n4) Разрешите отладку по USB на телефоне когда появится окно;\n\n5) Теперь можно использовать скрипт для управления устройством.\n\nAuto-root\n\nEN: Auto root will automatically flash your device with the file you specify. You will need to provide the full path to your file (Magisk.zip, boot.img, KernelSU.zip, etc.) Example linux: /home/user/Downloads/Magisk-v26.1.zip\nExample windows: C:\\Users\YourName\Downloads\Magisk-v26.1.zip (its EXAMPLE, you need to check the full path by yourself)\n\nWARNING: This will reboot your device into TWRP recovery. Make sure TWRP is installed.\nRU: Авторут автоматически прошьёт ваше устройство указанным файлом. Вам нужно будет указать полный путь до файла (Magisk.zip, boot.img, KernelSU.zip и т.д.) Пример Линукс: /home/user/Downloads/Magisk-v26.1.zip\nПример Виндовс: C:\\Users\YourName\Downloads\Magisk-v26.1.zip (это ПРИМЕР, вам нужно самим ввести точный путь до файла)\nВНИМАНИЕ: Это перезагрузит устройство в TWRP recovery. Убедитесь что TWRP установлен.\n')
                exit_from_guide = input('\nPress "Enter" to return back')
                if exit_from_guide == '':
                    clear_cls()
                    break
    except KeyboardInterrupt:
        print('\nExiting...')

# important / важное
def pair_connect():
        print('(mas) Seems like your port longer than 4')
        print('\n\nEN: Looks like your Android version is higher than 10. Tap on "Wireless debugging" and then tap "Pair device with pairing code" and type the ip from there and then press enter and type the code. Then you need to type the ip not from "Pair device with pairing code".\n\nRU: Похоже что ваша версия Android выше 10. Нажмите на "Беспроводная отладка" и затем нажмите "Подключить устройство с помощью кода подключения" и введите IP оттуда, затем нажмите enter и введите код. После этого вам нужно ввести IP не из "Подключить устройство с помощью кода подключения".\n\n')
        pair_ip = input('Pair ip: ')
        code = input('Enter pairing code: ')
        pair_run = subprocess.run(['adb', 'pair', pair_ip], input=code, capture_output=True, text=True)
        ip2 = input('Now enter the main IP (not pair ip): ')
        result2 = subprocess.run(['adb', 'connect', ip2], capture_output=True, text=True, timeout=10)
        if 'refused' in result2.stdout or 'refused' in result2.stderr:
            print('(mas) Fail! Connection refused')
        elif 'already connected' in result2.stdout:
            print('(mas) Already connected!')
        elif 'error' in pair_run.stderr or 'error' in pair_run.stdout:
            print('(mas) Fail! An error occurred (adb may print out the error above)')
            return
        else:
            print('(mas) Connected!')
            list_of_commands()
            return

def wireless_connect():
    clear_cls()
    print('(mas) Checking "for_wireless_connect.txt" for ip...')
    try:
        while True:
            with open('for_wireless_connect.txt', 'r') as f:
                ip = f.read()
            if ip == '':
                with open('for_wireless_connect.txt', 'w') as f:
                    ip = input('Enter your xxx.xxx.x.x:xxxx... from developer mode/wireless connect: ')
                    finder = ip.find(':') + 1
                    if ip == '':
                        print('(mas) Incorrect format! Try again with xxx.xxx.x.x:xxxx... format')
                        continue
                    elif len(ip[finder:]) > 4:
                        f.write(str(ip))
                        pair_connect()
                        return
                    f.write(str(ip))
            while ip != '':
                do_you_want_to_add = input('Do you want to add another ip? (y/n): ')
                if do_you_want_to_add == 'y':
                    ip = input('Enter your xxx.xxx.x.x:xxxx... from developer mode/wireless connect: ')
                    with open('for_wireless_connect.txt', 'a') as f:
                        if ':' in ip:
                            f.write('\n' + ip)
                        else:
                            print('(mas) Incorrect format! Try again with xxx.xxx.x.x:xxxx... format')
                            continue
                else:
                    break

            finder = ip.find(':') + 1
            try:
                with open('for_wireless_connect.txt', 'r') as f:
                    content = f.read()
                if len(content.split('\n')) > 1:
                    print(f'(mas) Seems that you have more ip\'s than 1. Choose between {content} (1 OR 2 OR ETC COUNT OF THE IP)')
                    the_choice = int(input('Choose one: '))
                    if the_choice != '':
                        ips = content.split('\n')
                        ip = ips[the_choice - 1]
                        finder = ip.find(':') + 1
                    if len(ip[finder:]) > 4:
                        check_connection = subprocess.run(['adb', 'devices'], capture_output=True, text=True)
                        if ip in check_connection.stdout or ip in check_connection.stderr:
                            print('(mas) Already connected!')
                            list_of_commands()
                            break
                        pair_connect()
                        return
            except ValueError:
                print('(mas) Fail! (Invalid input) Please enter a number of ip (1, 2, 3...)')
                break

            result = subprocess.run(['adb', 'connect', ip], capture_output=True, text=True, timeout=10)

            if 'already connected' in result.stdout:
                print('(mas) Already connected!')
                list_of_commands()
                break
            elif 'failed' in result.stdout or 'failed' in result.stderr:
                print('(mas) Fail! Erasing "for_wireless_connect.txt"...')
                with open('for_wireless_connect.txt', 'w') as f:
                    f.write('')
                print('(mas) Done!')
                with open('for_wireless_connect.txt', 'w') as f:
                    ip = input('Enter your xxx.xxx.x.x:xxxx... from developer mode/wireless connect: ')
                    f.write(str(ip))
                if len(ip[finder:]) > 4:
                    check_connection = subprocess.run(['adb', 'devices'], capture_output=True, text=True)
                    if ip in check_connection.stdout or ip in check_connection.stderr:
                        print('(mas) Already connected!')
                        list_of_commands()
                        break
                    pair_connect()
                    return

            elif 'refused' in result.stdout or 'refused' in result.stderr:
                print('(mas) Fail! Connection refused')
                break
            else:
                print('(mas) Connected!')
                list_of_commands()
                break

    except subprocess.TimeoutExpired:
        print('(mas) Fail! Erasing "for_wireless_connect.txt"...')
        with open('for_wireless_connect.txt', 'w') as f:
            f.write('')
        print('(mas) Done!')
        with open('for_wireless_connect.txt', 'w') as f:
            ip = input('Enter your xxx.xxx.x.x:xxxx... from developer mode/wireless connect: ')
            f.write(str(ip))

def list_of_commands():
    list_title = '''
                              _                                     
    | o  _ _|_    _ _|_    _  _  ._ _  ._ _   _. ._   _|  _ 
    | | _>  |_   (_) |    (_ (_) | | | | | | (_| | | (_| _> 
                                                            '''

    print(list_title, '\n')
    print('list mini "guide"\nEN: To open an app, press 4 to see all installed packages, then type: start com.yourpackagehere\nRU: Чтобы открыть приложение, нажмите 4 чтобы увидеть все пакеты, затем введите: start com.твоеназваниепакета\nEN: To tap on coordinates, type: tap X Y (e.g. tap 100 200)\nRU: Чтобы нажать на координаты, введите: tap X Y (например tap 100 200)\nEN: The command list is unlimited - you can write any ADB command - this type of commands is "Custom" commands\nRU: Список команд неограничен — вы можете писать любую команду ADB — этот тип команд называется "Кастомными" командами\nPress Enter to exit the command panel\n\n')
    print('[*]------------|------------[*]\ncheck list mini "guide" first\n--------------------------------\n1. Home Button\n2. Back Button\n3. Screenshot\n4. Show all packages (apps)\n5. Swipe up\n5.1 Swipe down\n5.2 Swipe left\n5.3 Swipe right\n6. Volume up (can contain multiplier, default 1. example 6 10 - ups volume 10 times)\n6.1 Volume down (can contain multiplier, default 1. example 6 10 - downs volume 10 times)\n[*]------------|------------[*]\n')
    try:
        while True:
            command = input('\nChoose one: ').split()
            dict_c_l = {
                '1': lambda: subprocess.run(['adb', 'shell', 'input', 'keyevent', '3']),
                '2': lambda: subprocess.run(['adb', 'shell', 'input', 'keyevent', '4']),
                '3': lambda: subprocess.run(['adb', 'shell', 'screencap', '/sdcard/screen.png']),
                '4': lambda: subprocess.run(['adb', 'shell', 'pm', 'list', 'packages']),
                '5':   lambda: subprocess.run(['adb', 'shell', 'input', 'swipe', '500', '800', '500', '400', '300']),  # up / вверх
                '5.1': lambda: subprocess.run(['adb', 'shell', 'input', 'swipe', '500', '400', '500', '800', '300']),  # down / вниз
                '5.2': lambda: subprocess.run(['adb', 'shell', 'input', 'swipe', '900', '800', '400', '800', '300']),  # left / влево
                '5.3': lambda: subprocess.run(['adb', 'shell', 'input', 'swipe', '400', '800', '900', '800', '300']),  # right / вправо
            }
            if command[0] in dict_c_l:
                dict_c_l[command[0]]()
                print('Done!')
            elif command[0] == 'tap':
                subprocess.run(['adb', 'shell', 'input', 'tap', command[1], command[2]])
                print('Done!')
            elif command[0] == '6':
                times = int(command[1]) if len(command) > 1 else 1
                for up in range(times):
                    subprocess.run(['adb', 'shell', 'input', 'keyevent', '24'])
                print('Done!')
            elif command[0] == '6.1':
                times = int(command[1]) if len(command) > 1 else 1
                for down in range(times):
                    subprocess.run(['adb', 'shell', 'input', 'keyevent', '25'])
                print('Done!')
            elif command[0] == 'start':
                subprocess.run(['adb', 'shell', 'monkey', '-p', command[1], '1'])
                print('Done!')
            elif command[0] == 'adb':
                subprocess.run(command)
                print('Done!')
            elif command[0] == '':
                break
            else:
                print('(mas) Unknown command! Custom commands must start with "adb"')
    except IndexError:
        clear_cls()
        return

def list_of_commands_forusb(): # this function contains auto-root feature with the same functional as default list of commands
    list_title = '''
                                  _                                     
        | o  _ _|_    _ _|_    _  _  ._ _  ._ _   _. ._   _|  _ 
        | | _>  |_   (_) |    (_ (_) | | | | | | (_| | | (_| _> 
                                                                '''

    print(list_title, '\n')
    print('list mini "guide"\nEN: To open an app, press 4 to see all installed packages, then type: start com.yourpackagehere\nRU: Чтобы открыть приложение, нажмите 4 чтобы увидеть все пакеты, затем введите: start com.твоеназваниепакета\nEN: To tap on coordinates, type: tap X Y (e.g. tap 100 200)\nRU: Чтобы нажать на координаты, введите: tap X Y (например tap 100 200)\nEN: The command list is unlimited - you can write any ADB command - this type of commands is "Custom" commands\nRU: Список команд неограничен — вы можете писать любую команду ADB — этот тип команд называется "Кастомными" командами\nEN: For auto-root type root (CHECK THE GUIDE FROM MENU BEFORE TYPING IT)\nRU: Для авто-рута введите root (ПОСМОТРИТЕ ГАЙД ИЗ МЕНЮ ПРЕЖДЕ ЧЕМ ВВОДИТЬ ЭТО)\nPress Enter to exit the command panel\n\n')
    print('[*]------------|------------[*]\ncheck list mini "guide" first\n--------------------------------\n1. Home Button\n2. Back Button\n3. Screenshot\n4. Show all packages (apps)\n5. Swipe up\n5.1 Swipe down\n5.2 Swipe left\n5.3 Swipe right\n6. Volume up (can contain multiplier, default 1. example 6 10 - ups volume 10 times)\n6.1 Volume down (can contain multiplier, default 1. example 6 10 - downs volume 10 times)\nroot - For Auto-root feature (CHECK THE GUIDE FROM MENU BEFORE TYPING IT)\n[*]------------|------------[*]\n')
    try:
        while True:
            command = input('\nChoose one: ').split()
            dict_c_l = {
                '1': lambda: subprocess.run(['adb', 'shell', 'input', 'keyevent', '3']),
                '2': lambda: subprocess.run(['adb', 'shell', 'input', 'keyevent', '4']),
                '3': lambda: subprocess.run(['adb', 'shell', 'screencap', '/sdcard/screen.png']),
                '4': lambda: subprocess.run(['adb', 'shell', 'pm', 'list', 'packages']),
                '5': lambda: subprocess.run(['adb', 'shell', 'input', 'swipe', '500', '800', '500', '400', '300']),  # up / вверх
                '5.1': lambda: subprocess.run(['adb', 'shell', 'input', 'swipe', '500', '400', '500', '800', '300']), # down / вниз
                '5.2': lambda: subprocess.run(['adb', 'shell', 'input', 'swipe', '900', '800', '400', '800', '300']), # left / влево
                '5.3': lambda: subprocess.run(['adb', 'shell', 'input', 'swipe', '400', '800', '900', '800', '300']), # right / вправо
                'root': auto_root
            }
            if command[0] in dict_c_l:
                dict_c_l[command[0]]()
                print('Done!')
            elif command[0] == 'tap':
                subprocess.run(['adb', 'shell', 'input', 'tap', command[1], command[2]])
                print('Done!')
            elif command[0] == '6':
                times = int(command[1]) if len(command) > 1 else 1
                for up in range(times):
                    subprocess.run(['adb', 'shell', 'input', 'keyevent', '24'])
                print('Done!')
            elif command[0] == '6.1':
                times = int(command[1]) if len(command) > 1 else 1
                for down in range(times):
                    subprocess.run(['adb', 'shell', 'input', 'keyevent', '25'])
                print('Done!')
            elif command[0] == 'start':
                subprocess.run(['adb', 'shell', 'monkey', '-p', command[1], '1'])
                print('Done!')
            elif command[0] == 'adb':
                subprocess.run(command)
                print('Done!')
            elif command[0] == '':
                break
            else:
                print('(mas) Unknown command! Custom commands must start with "adb"')
    except IndexError:
        clear_cls()
        return

def usb_connect():
    clear_cls()
    print('If you dont know how to use USB connect - check the guide in the menu (type ? for it)')
    printed = False
    while True:
        check_for_device = subprocess.run(['adb', 'devices'], capture_output=True, text=True)
        lines = check_for_device.stdout.strip().split('\n')
        for line in lines[1:]:
            if '\tdevice' in line and ':' not in line:
                list_of_commands_forusb()
                return
        if not printed:
            print('(mas) No device is found, waiting for connection...')
            printed = True

def auto_root():
    printed1 = False
    printed2 = False
    printed3 = False
    start_count_recovery = time.time()
    title_auto_root = '''
   ###    ##     ## ########  #######          ########   #######   #######  ######## 
  ## ##   ##     ##    ##    ##     ##         ##     ## ##     ## ##     ##    ##    
 ##   ##  ##     ##    ##    ##     ##         ##     ## ##     ## ##     ##    ##    
##     ## ##     ##    ##    ##     ## ####### ########  ##     ## ##     ##    ##    
######### ##     ##    ##    ##     ##         ##   ##   ##     ## ##     ##    ##    
##     ## ##     ##    ##    ##     ##         ##    ##  ##     ## ##     ##    ##    
##     ##  #######     ##     #######          ##     ##  #######   #######     ##        
'''
    print(title_auto_root + '\n\n')
    print('(mas) Before we start...')
    sdcard_or_push = input('Type 1 if you want to install .zip from your phone / Type 2 if you want to install .zip from your computer / Type 3 if you want to install .img from your computer (fastboot): ')
    print('(mas) Rebooting into recovery...')
    subprocess.run(['adb', 'reboot', 'recovery'])
    while True:
        check_for_device = subprocess.run(['adb', 'devices'], capture_output=True, text=True)
        lines = check_for_device.stdout.strip().split('\n')
        for line in lines[1:]:
            if '\trecovery' in line and ':' not in line:
                print('(mas) Done!')
                path_to_file = input('Your .zip file path: ')
                if not path_to_file.endswith('.zip'):
                    print('(mas) Only .zip files are supported right now!')
                    continue
                if sdcard_or_push == '1':
                    flash_result = subprocess.run(['adb', 'shell', 'twrp', 'install', path_to_file], capture_output=True, text=True)
                    if 'Done processing script file' in flash_result.stdout or 'Done processing script file' in flash_result.stderr:
                        print('(mas) Done! Rebooting into system...')
                        subprocess.run(['adb', 'reboot', 'system'])
                        print('(mas) Returning back to the command list!')
                        return
                elif sdcard_or_push == '2':
                    subprocess.run(['adb', 'push', path_to_file, '/sdcard/mas_file.zip'])
                    flash_result = subprocess.run(['adb', 'shell', 'twrp', 'install', '/sdcard/mas_file.zip'],capture_output=True, text=True)
                    if 'Done processing script file' in flash_result.stdout or 'Done processing script file' in flash_result.stderr:
                        print('(mas) Done! Rebooting into system...')
                        subprocess.run(['adb', 'reboot', 'system'])
                        print('(mas) Returning back to the command list!')
                        return
                elif sdcard_or_push == '3':
                    print('(mas) Rebooting into bootloader...')
                    subprocess.run(['adb', 'reboot', 'bootloader'])
                    while True:
                        check_for_device_fastboot = subprocess.run(['fastboot', 'devices'], capture_output=True, text=True)
                        if not printed3:
                            print('(mas) No device is found, waiting for connection...')
                            printed3 = True
                        if 'device' in check_for_device_fastboot.stdout or 'device' in check_for_device_fastboot.stderr:
                            print('(mas) Done!')
                            path_to_file = input('Your .img file path: ')
                            print('(mas) Hint: Type 2 for init, Type 1 for boot')
                            init_or_boot = input('Init_boot or boot: ')
                            boot_status = subprocess.run(['fastboot', 'getvar', 'has-slot:boot'], capture_output=True, text=True)
                            if ('yes' in boot_status.stdout or 'yes' in boot_status.stderr) and init_or_boot == '2':
                                subprocess.run(['fastboot', 'flash', 'init_boot_a', path_to_file])
                                time.sleep(0.3)
                                subprocess.run(['fastboot', 'flash', 'init_boot_b', path_to_file])
                                time.sleep(0.3)
                                subprocess.run(['fastboot', 'reboot'])
                                print('(mas) Done! Rebooting')
                                return
                            elif ('yes' in boot_status.stdout or 'yes' in boot_status.stderr) and init_or_boot == '1':
                                subprocess.run(['fastboot', 'flash', 'boot_a', path_to_file])
                                time.sleep(0.3)
                                subprocess.run(['fastboot', 'flash', 'boot_b', path_to_file])
                                time.sleep(0.3)
                                subprocess.run(['fastboot', 'reboot'])
                                print('(mas) Done! Rebooting')
                                return
                            elif ('no' in boot_status.stdout or 'no' in boot_status.stderr) and init_or_boot == '2':
                                subprocess.run(['fastboot', 'flash', 'init_boot', path_to_file])
                                time.sleep(0.3)
                                subprocess.run(['fastboot', 'reboot'])
                                print('(mas) Done! Rebooting')
                                return
                            elif ('no' in boot_status.stdout or 'no' in boot_status.stderr) and init_or_boot == '1':
                                subprocess.run(['fastboot', 'flash', 'boot', path_to_file])
                                time.sleep(0.3)
                                subprocess.run(['fastboot', 'reboot'])
                                print('(mas) Done! Rebooting')
                                return
        if not printed1:
            print('(mas) No recovery is found, waiting for connection...')
            printed1 = True
        if time.time() - start_count_recovery > 45 and not printed2:
            print('(mas) If device is not detected - go to TWRP Mount and toggle MTP off')
            printed2 = True

# unimportant / неважное (2)

if __name__ == "__main__":
    apple_title()
    menu()