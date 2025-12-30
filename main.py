import keyboard as k
from pygame import mixer
from os import path
import pythoncom
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
import sys
from PyQt5 import uic
import os
import numpy as np
from scipy.io import wavfile


#---------------$ main variables $---------------#
BASE_DIR = path.dirname(__file__)
mixer.init()
RUN_COMMAND = True


#---------------$ QT $---------------#
class Desktop(QTableWidgetSelectionRange, QMainWindow):
    def __init__(self):
        super(Desktop, self).__init__()
        uic.loadUi('main.ui',self)
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        #- get current screen size
        screen = QApplication.primaryScreen()
        size = screen.size()
        screen_width = size.width()
        screen_height = size.height()
        #- set app size by current screen size
        self.setGeometry(0, 0, screen_width, screen_height)
        #- set image label x and y
        self.label.move(445, 200)
        #- set voice label x and y
        self.talking_lbl.move(560, 700)
        #- play sound -#
        self.play_monster_notebook()


    #---------------$ open pc volume $---------------#
    def open_volume(self):
        pythoncom.CoInitialize()
        try:
            devices = AudioUtilities.GetSpeakers()
            interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
            volume = cast(interface, POINTER(IAudioEndpointVolume))
            if volume.GetMute():
                volume.SetMute(0, None)
            volume.SetMasterVolumeLevelScalar(0.3, None)  #- 1 = 100
        finally:
            pythoncom.CoUninitialize()
        
    

    
    #---------------$ num 0 presse function $---------------#
    def play_monster_notebook(self):
        if mixer.music.get_busy():
            return
        self.open_volume()
        sound_file = path.join(BASE_DIR, "voices", "monster-notebook.mp3")
        sound_file = path.normpath(sound_file)
        mixer.music.load(sound_file)
        mixer.music.play()

        #- check voice finished -#
        self.check_timer = QTimer()
        self.check_timer.timeout.connect(self.check_voice_finished)
        self.check_timer.start(100)


    #--------------- check voice defs ---------------#
    def check_voice_finished(self):
        if not mixer.music.get_busy():
            self.check_timer.stop()
            self.on_voice_finished()

    def on_voice_finished(self):
        self.close()
        os._exit(1)



def app_main():
    desktop=QApplication(sys.argv)
    window=Desktop()
    window.show()
    desktop.exec_()



if __name__=='__main__':
    k.add_hotkey('num 0', app_main)
    k.wait()

