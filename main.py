import time
import subprocess
import numpy as np
from concurrent.futures import ThreadPoolExecutor
import sys
import os
from PySide6.QtWidgets import (QApplication,QWidget,QPushButton,
                               QLineEdit,QHBoxLayout,QVBoxLayout,
                               QMainWindow,QLabel,QGroupBox,
                               QFormLayout,QMessageBox, QRadioButton,QCheckBox)
from PySide6.QtGui import QImage,QPixmap,QMouseEvent,QKeyEvent,QIntValidator
from adbutils import adb
import scrcpy
from PySide6.QtCore import QDateTime,QTimer
if not QApplication.instance():
    app = QApplication([])
else:
    app = QApplication.instance()
import ocrClass
import win_loss_Class,MatchHandlerClass,lineChangeClass
import autoClass
import threading
import StairsClass
import simpleOcrClassPaddle
import random
import const






cashx,cashy,cashw,cashh=250,280,200,40
class Win(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ADB投屏")
        #self.setGeometry(0,0,100,100)
        center_widget=QWidget()
        self.setCentralWidget(center_widget)
        toplayout=QHBoxLayout(center_widget)

        #视频流窗口演示
        self.max_width = 600
        widget1=QGroupBox('S1')
        widget1_layout=QVBoxLayout()
        widget1_btnlayout=QHBoxLayout()
        self.screen1=QLabel('IMAGE')
        self.screen1.setStyleSheet("background-color: black;")
        self.saveBtn=QPushButton('Save',widget1)
        self.homeBtn=QPushButton('Home',widget1)
        self.backBtn=QPushButton('Back',widget1)
        widget1_layout.addWidget(self.screen1)
        widget1_btnlayout.addWidget(self.saveBtn)
        widget1_btnlayout.addWidget(self.homeBtn)
        widget1_btnlayout.addWidget(self.backBtn)
        widget1_layout.addLayout(widget1_btnlayout)
        widget1.setLayout(widget1_layout)

        #投屏控制窗演示
        widget2=QGroupBox()
        widget2.setFixedHeight(100)
        #self.setCentralWidget(widget)
        self.cbtn=QPushButton('连接设备',widget2)
        self.cbtn.setEnabled(False)
        #self.cbtn.setFixedSize(100,20)
        self.dbtn=QPushButton('断开设备',widget2)
        self.dbtn.setEnabled(False)
        #self.dbtn.setFixedSize(100,100)
        self.serialtext=QLineEdit('SerialNumb',widget2)
        self.serialtext.setReadOnly(True)
        self.testbtn = QPushButton('测试', widget2)
        #控制窗布局
        btnlayout = QHBoxLayout()
        btnlayout.addWidget(self.cbtn)
        btnlayout.addWidget(self.dbtn)
        btnlayout.addWidget(self.testbtn)
        widget2_layout=QVBoxLayout()
        widget2_layout.addWidget(self.serialtext)
        widget2_layout.addLayout(btnlayout)
        widget2.setLayout(widget2_layout)

        #投屏信息窗
        widget3=QGroupBox()

        #实时帧变量
        self.frame_view=np.zeros((2376, 1080, 3),np.uint8)

        #投屏信息窗变量
        self.cash=0.00
        self.cash_goal=0
        self.cash_img=np.zeros((cashh,cashw,3),np.uint8)
        self.cashBet=10  #盈利目标金额绝对值
        self.cashtextupdate_count = 0
        self.confidence=-1




        #金额显示
        self.cashtext=QLineEdit(f'{self.cash}',widget3)
        self.cashtext.setFixedSize(200,20)
        self.cashtext.setReadOnly(True)
        self.cashlabel=QLabel(widget3)
        self.cashlabel.setText("余额")
        self.cashlabel.setBuddy(self.cashtext)

        #时间显示
        self.time = QDateTime.currentDateTime()
        self.timelabel=QLabel('系统时间',widget3)

        #目标金额显示
        self.bet_cash_text=QLineEdit(f'{self.cashBet}',widget3)
        #self.bet_cash_text.setReadOnly(True)
        self.bet_cash_text.setFixedSize(200,20)
        validator = QIntValidator(0, 1000000, self)  # 设置范围（0-1000000）
        self.bet_cash_text.setValidator(validator)
        self.bet_cash_text.editingFinished.connect(
            lambda: setattr(self, 'cashBet', int(self.bet_cash_text.text()))
        )
        self.bet_cash_text.editingFinished.connect(
            lambda: print(f'目标金额:{self.cashBet}')
        )

        self.bet_label = QLabel(widget3)
        self.bet_label.setText("目标金额")
        self.bet_label.setBuddy(self.bet_cash_text)

        #匹配信息窗



        #匹配置信度
        self.win_layout = QHBoxLayout()
        self.win_matching_error_label = QLabel('匹配错误', widget3)
        self.win_confidence_label = QLabel('WIN', widget3)
        self.win_confidence_label.setFixedSize(100, 20)
        self.win_confidence_text = QLineEdit(f'{self.confidence}', widget3)
        self.win_confidence_text.setReadOnly(True)
        self.win_confidence_text.setFixedSize(50, 20)
        self.win_confidence_label.setBuddy(self.win_confidence_text)
        self.win_layout.addWidget(self.win_confidence_label)
        self.win_layout.addWidget(self.win_confidence_text)
        self.win_layout.addWidget(self.win_matching_error_label)
        self.winCount = 0
        self.lastWinCount=0
        self.lastWin=False

        self.loss_layout = QHBoxLayout()
        self.loss_matching_error_label = QLabel('匹配错误', widget3)
        self.loss_confidence_label = QLabel('Loss', widget3)
        self.loss_confidence_label.setFixedSize(100, 20)
        self.loss_confidence_text = QLineEdit(f'{self.confidence}', widget3)
        self.loss_confidence_text.setReadOnly(True)
        self.loss_confidence_text.setFixedSize(50, 20)
        self.loss_confidence_label.setBuddy(self.loss_confidence_text)
        self.loss_layout.addWidget(self.loss_confidence_label)
        self.loss_layout.addWidget(self.loss_confidence_text)
        self.loss_layout.addWidget(self.loss_matching_error_label)
        self.lossCount = 0
        self.lastLossCount = 0
        self.lossIndex = 0
        self.lastLoss=False


        self.fair_layout = QHBoxLayout()
        self.fair_matching_error_label = QLabel('匹配错误', widget3)
        self.fair_confidence_label = QLabel('Fair', widget3)
        self.fair_confidence_label.setFixedSize(100, 20)
        self.fair_confidence_text = QLineEdit(f'{self.confidence}', widget3)
        self.fair_confidence_text.setReadOnly(True)
        self.fair_confidence_text.setFixedSize(50, 20)
        self.fair_confidence_label.setBuddy(self.fair_confidence_text)
        self.fair_layout.addWidget(self.fair_confidence_label)
        self.fair_layout.addWidget(self.fair_confidence_text)
        self.fair_layout.addWidget(self.fair_matching_error_label)
        self.fairCount = 0
        self.lastFair=False

        self.lineChange_layout=QHBoxLayout()
        self.lineChange_matching_error_label = QLabel('匹配错误', widget3)
        self.lineChange_confidence_label=QLabel('线路切换置信度',widget3)
        self.lineChange_confidence_label.setFixedSize(100, 20)
        self.lineChange_confidence_text = QLineEdit(f'{self.confidence}', widget3)
        self.lineChange_confidence_text.setReadOnly(True)
        self.lineChange_confidence_text.setFixedSize(50, 20)
        self.lineChange_confidence_label.setBuddy(self.lineChange_confidence_text)
        self.lineChange_layout.addWidget(self.lineChange_confidence_label)
        self.lineChange_layout.addWidget(self.lineChange_confidence_text)
        self.lineChange_layout.addWidget(self.lineChange_matching_error_label)
        self.lineChange_flag=False



        self.gameMode_layout = QHBoxLayout()
        self.gameMode_matching_error_label = QLabel('匹配错误', widget3)
        self.gameMode_confidence_label = QLabel('gameMode置信度', widget3)
        self.gameMode_confidence_label.setFixedSize(100, 20)
        self.gameMode_confidence_text = QLineEdit(f'{self.confidence}', widget3)
        self.gameMode_confidence_text.setReadOnly(True)
        self.gameMode_confidence_text.setFixedSize(50, 20)
        self.gameMode_layout.addWidget(self.gameMode_confidence_label)
        self.gameMode_layout.addWidget(self.gameMode_confidence_text)
        self.gameMode_layout.addWidget(self.gameMode_matching_error_label)
        self.gameMode_flag = False

        self.opt_layout = QHBoxLayout()
        self.opt_matching_error_label = QLabel('匹配错误', widget3)
        self.opt_confidence_label = QLabel('opt置信度', widget3)
        self.opt_confidence_label.setFixedSize(100, 20)
        self.opt_confidence_text = QLineEdit(f'{self.confidence}', widget3)
        self.opt_confidence_text.setReadOnly(True)
        self.opt_confidence_text.setFixedSize(50, 20)
        self.opt_layout.addWidget(self.opt_confidence_label)
        self.opt_layout.addWidget(self.opt_confidence_text)
        self.opt_layout.addWidget(self.opt_matching_error_label)
        self.opt_flag = False

        self.tableList_layout = QHBoxLayout()
        self.tableList_matching_error_label = QLabel('匹配错误', widget3)
        self.tableList_confidence_label = QLabel('tableList置信度', widget3)
        self.tableList_confidence_label.setFixedSize(100, 20)
        self.tableList_confidence_text = QLineEdit(f'{self.confidence}', widget3)
        self.tableList_confidence_text.setReadOnly(True)
        self.tableList_confidence_text.setFixedSize(50, 20)
        self.tableList_layout.addWidget(self.tableList_confidence_label)
        self.tableList_layout.addWidget(self.tableList_confidence_text)
        self.tableList_layout.addWidget(self.tableList_matching_error_label)
        self.tableList_flag = False

        self.betBegin_layout = QHBoxLayout()
        self.betBegin_matching_error_label = QLabel('匹配错误', widget3)
        self.betBegin_confidence_label = QLabel('betBegin置信度', widget3)
        self.betBegin_confidence_label.setFixedSize(100, 20)
        self.betBegin_confidence_text = QLineEdit(f'{self.confidence}', widget3)
        self.betBegin_confidence_text.setReadOnly(True)
        self.betBegin_confidence_text.setFixedSize(50, 20)
        self.betBegin_layout.addWidget(self.betBegin_confidence_label)
        self.betBegin_layout.addWidget(self.betBegin_confidence_text)
        self.betBegin_layout.addWidget(self.betBegin_matching_error_label)
        self.betBegin_flag = False
        #信息窗口布局
        widget3_buddylayout=QFormLayout()
        widget3_buddylayout.addRow(self.cashlabel,self.cashtext)
        widget3_buddylayout.addRow(self.bet_label,self.bet_cash_text)
        widget3_buddylayout.addRow(self.lineChange_layout)
        widget3_buddylayout.addRow(self.gameMode_layout)
        widget3_buddylayout.addRow(self.opt_layout)
        widget3_buddylayout.addRow(self.tableList_layout)
        widget3_buddylayout.addRow(self.betBegin_layout)
        widget3_buddylayout.addRow(self.win_layout)
        widget3_buddylayout.addRow(self.loss_layout)
        widget3_buddylayout.addRow(self.fair_layout)

        #系统时间置于最底层
        widget3_buddylayout.addWidget(self.timelabel)
        widget3.setLayout(widget3_buddylayout)

        self.video_display_checkbox = QCheckBox('显示视频流', widget2)
        self.video_display_checkbox.setChecked(True)  # Default to show video
        btnlayout.addWidget(self.video_display_checkbox)

        # Connect the checkbox to a slot function
        self.video_display_checkbox.stateChanged.connect(self.toggle_video_display)
        


        #组装各窗口
        widget4=QGroupBox()
        w4layout=QVBoxLayout()
        w4layout.addWidget(widget2)
        w4layout.addWidget(widget3)
        widget4.setLayout(w4layout)
        #组装控制&信息窗
        control_layout=QVBoxLayout()
        control_layout.addLayout(widget2_layout)
        control_layout.addLayout(widget3_buddylayout)
        #组装视频窗与控制&信息窗
        toplayout.addWidget(widget1)
        toplayout.addWidget(widget4)


#       以上为UI
#--------------------------------------------------------

#       setup Devices

#-------------------------------------------------------
        self.devices = self.list_devices()
        self.alive=True
        self.choose_device(device=self.devices[0])

        if self.alive:
            self.device=adb.device(serial=self.serialtext.text())
            self.connected=True
            self.cbtn.setEnabled(False)
            self.dbtn.setEnabled(True)
            self.alive=True
        else:
            self.device=None
            self.connected=False
            self.cbtn.setEnabled(True)
            self.dbtn.setEnabled(False)
            self.alive=False

        print(self.device,adb.server_version())

# --------------------------------------------------------

        #       setup scrcpy.Client

# -------------------------------------------------------
        self.client=scrcpy.Client(
            device=self.device,
            bitrate=5000000,
            max_fps=30,
            encoder_name=None,
            flip = False,
            max_width=0

        )
#多线程状态服务
        #线程状态管理器
        self.operation_state = autoClass.OperationState()
        self.operation_tool = autoClass.OperationTool(self.operation_state)
        #线程池
        self.thread_pool = ThreadPoolExecutor(max_workers=10)
        #添加操作按钮 (在widget2布局中添加)
        self.operationBtn = QPushButton('中断操作', widget2)
        btnlayout.addWidget(self.operationBtn)  # 添加到现有按钮布局

        self.workBtn = QPushButton('执行挂机', widget2)
        btnlayout.addWidget(self.workBtn)  # 添加到现有按钮布局
        #连接操作按钮信号
        self.operationBtn.clicked.connect(self.execute_safe_operation)
        self.workBtn.clicked.connect(self.on_choice)
        self.workBtn.clicked.connect(lambda: self.radio1.setEnabled(False))
        self.workBtn.clicked.connect(lambda: self.radio2.setEnabled(False))
        self.workBtn.clicked.connect(self.start_work)
        self.radio1 = QRadioButton("Stairs")
        self.radio2 = QRadioButton("Same")
        self.radio1.setChecked(True)  # 默认选中[3](@ref)
        btnlayout.addWidget(self.radio1)
        btnlayout.addWidget(self.radio2)

        self.radio1.toggled.connect(self.on_choice)
        self.radio2.toggled.connect(self.on_choice)
#定时器服务
        self.timer=QTimer(self)   #用于界面时间mian显示时间
        self.mtimer_Work=QTimer(self) #用于检测是否正常游戏
        self.mtimer_reset=QTimer(self) #用于重置游戏流程
        self.htimer_fail = QTimer(self) #用于失败重置


#文字识别服务
        self.ocr_thread = ocrClass.OCRThread()
       # self.table_choice_thread = eightRegionsOcrClass.OCRAreaMonitor(const.MONITOR_REGIONS)
        self.table_choice_moniter = simpleOcrClassPaddle.OCRAreaMonitor(const.MONITOR_REGIONS)

        #模板匹配服务

        self.lineChange_thread=lineChangeClass.TemplateMatchingThread(threshold=0.95,
                                                                    state_manager=self.operation_state)
        self.lineChange_thread.add_template(name='opt',
                                            template_path='./doc/pic_template/reno_opt_template.jpg')
        self.lineChange_thread.add_template(name='gameMode',
                                            template_path='./doc/pic_template/reno_game_mode_template.jpg')
        self.lineChange_thread.add_template(name='tableList',
                                            template_path='./doc/pic_template/reno_table_list_template.jpg')
        self.lineChange_thread.add_template(name='betBegin',
                                            template_path='./doc/pic_template/reno_begin_template.jpg')
        self.lineChange_thread.add_template(name='lineChange',
                                            template_path='./doc/pic_template/reno_lineChangeTemplate.jpg')
        self.lineChange_thread.add_template(name='software',
                                            template_path='./doc/pic_template/reno_software.png')
        self.lineChange_thread.add_template(name='washCard',
                                            template_path='./doc/pic_template/reno_washCard.jpg')
        self.lineChange_thread.add_template(name='home',
                                            template_path='./doc/pic_template/reno_home_template.jpg')

        self.win_loss_thread=win_loss_Class.TemplateMatchingThread(threshold=0.95,
                                                                    state_manager=self.operation_state)
        self.win_loss_thread.add_template(name='win',
                                            template_path='./doc/pic_template/reno_win_page.png')
        self.win_loss_thread.add_template(name='loss',
                                            template_path='./doc/pic_template/reno_loss_page.png')
        # self.win_loss_thread.add_template(name='fair',
        #                                   template_path='./doc/pic_template/reno_fair_page.png')

        self.base=10
        self.nextBetMount=1
        self.betcolor = 1  #第一注下注BANK  
        #负追阶梯缆

        self.baseBetList =[[1, 2, 3, 4, 5],  # 第一层基码序列
                          [2, 4, 6, 8, 10],  # 第二层基码序列
                          [3, 6, 9, 12, 15]] # 第三层基码序列
        #自定义缆
        # self.baseBetList = [[1, 1, 1, 2, 2],  # 第一层基码序列
        #                     [1, 1, 2, 2, 2],  # 第二层基码序列
        #                     [2, 2, 2, 4, 4]]
        #平注
        self.sameBetList = [[1, 1, 1, 1, 1],  # 第一层基码序列
                            [1, 1, 1, 1, 1],  # 第二层基码序列
                            [1, 1, 1, 1, 1]]  # 第三层基码序列
        # 自定义缆
        # self.baseBetList = [[1, 1, 1, 2, 2],  # 第一层基码序列
        #                     [1, 1, 2, 2, 2],  # 第二层基码序列
        #                     [2, 2, 2, 4, 4]]
        self.stair=StairsClass.StaircaseBettingSystem(self.baseBetList)

        # 操作信号流
        self.match_Handler=MatchHandlerClass.TemplateMatchingHandler(state_manager=self.operation_state,Client=self.client,Base=self.base)

        #切换线路处理
        self.win_loss_thread.win_result.connect(self.update_win_match_result)
        self.win_loss_thread.loss_result.connect(self.update_loss_match_result)
        #self.win_loss_thread.fair_result.connect(self.update_fair_match_result)

        self.lineChange_thread.home_match_result.connect(self.handle_resetHome)

        self.lineChange_thread.washCard_match_result.connect(self.handle_washCard)

        self.lineChange_thread.software_match_result.connect(self.update_software_match_result)
        self.lineChange_thread.software_match_result.connect(self.handle_softwareUpdate)

        self.lineChange_thread.lineChange_match_result.connect(self.update_lineChange_match_result)
        self.lineChange_thread.lineChange_match_result.connect(self.handle_lineChange)
        # gameMode处理
        self.lineChange_thread.gameMode_match_result.connect(self.update_gameMode_match_result)
        self.lineChange_thread.gameMode_match_result.connect(self.handle_gameMode)
        # tableList处理
        self.lineChange_thread.tableList_match_result.connect(self.update_tableList_match_result)
        self.lineChange_thread.tableList_match_result.connect(self.handle_tableList)
        # betBegin处理
        self.lineChange_thread.bet_begin_match_result.connect(self.update_betBegin_match_result)
        self.lineChange_thread.bet_begin_match_result.connect(self.handle_betBegin)
        # 存取款处理
        self.lineChange_thread.opt_match_result.connect(self.update_opt_match_result)
        self.lineChange_thread.opt_match_result.connect(self.handle_opt)
        # error处理
        self.lineChange_thread.error_occurred.connect(self.match_Handler.handle_error)
        self.lineChange_thread.error_occurred.connect(self.update_total_match_error)
        # error启动服务






        #信号流

        #连接断开设备信号流
        self.cbtn.clicked.connect(self.connectDevice)
        self.dbtn.clicked.connect(self.disconnectDevice)
        self.testbtn.clicked.connect(self.clickTest)
        #self.testbtn.clicked.connect(self.handle_tableList)
        #文字识别信号流
        self.ocr_thread.result_signal.connect(self.update_check_cash)

        #定时器信号流
        self.timer.timeout.connect(self.updatewidget3)
        self.mtimer_Work.timeout.connect(self.checkWorking)         #游戏状态检测函数
        self.mtimer_reset.timeout.connect(self.resetWorking)        #循环游戏重置函数,回归到游戏起点
        self.htimer_fail.timeout.connect(self.reset_fail_Working)    #目标失败重置函数

        #投屏信号流
        self.client.add_listener(scrcpy.EVENT_INIT, self.on_init)
        self.client.add_listener(scrcpy.EVENT_FRAME, self.on_frame)






        # Bind controllers
        self.homeBtn.clicked.connect(self.on_click_home)
        self.backBtn.clicked.connect(self.on_click_back)
        self.saveBtn.clicked.connect(self.on_click_save)

        # Bind config
        #self.ui.combo_device.currentTextChanged.connect(self.choose_device)
        #self.ui.flip.stateChanged.connect(self.on_flip)

        # Bind mouse event
        self.screen1.mousePressEvent = self.on_mouse_event(scrcpy.ACTION_DOWN)
        self.screen1.mouseMoveEvent = self.on_mouse_event(scrcpy.ACTION_MOVE)
        self.screen1.mouseReleaseEvent = self.on_mouse_event(scrcpy.ACTION_UP)

        # Keyboard event
        self.screen1.keyPressEvent = self.on_key_event(scrcpy.ACTION_DOWN)
        self.screen1.keyReleaseEvent = self.on_key_event(scrcpy.ACTION_UP)


        #自定义信号流


#多线程休眠示例
    def execute_safe_operation(self):
        """安全执行操作的槽函数"""
        # 在单独线程中执行操作，避免阻塞UI
        operation_thread = threading.Thread(target=self.operation_tool.execute_operation_back)
        operation_thread.start()
        self.stop_server()
    def gotoHome(self):
        time.sleep(2)
        self.on_click_home()
        time.sleep(2)
        self.on_click_back()
        time.sleep(2)
        self.on_click_home()
    def start_work(self):

        self.stop_server()
        self.gotoHome()
        self.start_server()
    
    def start_work_threading(self):

        self.stop_server()
        self.gotoHome()
        self.start_server()

    def start_server(self):
        # # 1. 检测目标 QLineEdit 是否输入了有效的目标数字
        # target_input = self.bet_cash_text.text()  # 假设目标控件名为 target_lineedit

        # # 验证输入是否为有效数字（使用验证器确保输入是整数）
        # if not target_input.isdigit():
        #     QMessageBox.warning(self, "输入错误", "请输入有效的数字！")
        #     return

        # target_value = int(target_input)

        # # 检查是否在有效范围内（示例：0-255）F
        # if not (0 < target_value <= 100000):
        #     QMessageBox.warning(self, "范围错误", "请输入1-100000之间的数字！")
        #     return

        # 2. 调低手机背光
        subprocess.run(
            ["adb", "shell", "settings", "put", "system", "screen_brightness", "0"],
            check=False,
            timeout=10
        )

        if not self.timer.isActive():
            self.timer.start(1000)
            print('senconds start')

        # 启动5分钟定时器（如果尚未激活）

        if not self.mtimer_Work.isActive():
            self.mtimer_Work.start(1000 * 60 * 15)
            print('checkWorkingStart')#5分钟定时器

        # if not self.mtimer_reset.isActive():
        #     self.mtimer_reset.start(1000 * 60 * 30)
        #     print('resetStart')# 30分钟定时器
        # 启动OCR线程（如果尚未运行）
        if not self.ocr_thread.isRunning():
            self.ocr_thread.start()

        # 启动换线检测线程（如果尚未运行）
        if not self.lineChange_thread.isRunning():
            self.lineChange_thread.set_current_frame(None)
            self.lineChange_thread.start()

        # 启动胜负检测线程（如果尚未运行）
        if not self.win_loss_thread.isRunning():
            self.win_loss_thread.start()

        # 启动秒级定时器（如果尚未激活）




    def stop_server(self):

        if self.ocr_thread.isRunning():
            self.ocr_thread.safe_stop()

        # 启动换线检测线程（如果尚未运行）
        if self.lineChange_thread.isRunning():
            self.lineChange_thread.stop()

        # 启动胜负检测线程（如果尚未运行）
        if self.win_loss_thread.isRunning():
            self.win_loss_thread.stop()

        # 启动秒级定时器（如果尚未激活）
        # if self.timer.isActive():
        #     self.timer.stop()

        # 启动5分钟定时器（如果尚未激活）
        if self.mtimer_Work.isActive():
            self.mtimer_Work.stop()
            print('stopWorkTimer')

        # if self.mtimer_reset.isActive():
        #     self.mtimer_reset.stop()
        #     print('stopResettIMER')








    #匹配后处理函数
    def handle_betBegin(self, result_data=None,):  # 添加参数
        # 若信号携带参数，result_data会自动传入
        # 每帧文字识别
        self.cash_img=self.frame_view[cashy:cashy+cashh,cashx:cashx+cashw]
        self.ocr_thread.set_ocr_frame(self.cash_img)
        if self.lossIndex < 10:  #连续LOSS<10次继续下注
            self.thread_pool.submit(
                self.match_Handler.handle_betBegin_match_auto,
                result_data,
                self.nextBetMount,
                self.betcolor
            )
        else:
            self.lossIndex=0
            self.thread_pool.submit(
                self.match_Handler.handle_resetGame_match_auto,
                result_data
            )

    # 在 handle_tableList 方法中修改
    def handle_tableList(self, result_data=None):
        # 提交任务并获取Future对象
        tableNumb=random.randint(0, 3)
        self.thread_pool.submit(
                    self.match_Handler.handle_tableList_match_auto,
                    tableNumb
                )

    # 新增回调方法
    def on_table_index_result(self, tableIndex, result_data,is_timeout=False):
        if is_timeout:
            self.resetWorking()
        else:
            if tableIndex is not None:
                self.thread_pool.submit(
                    self.match_Handler.handle_tableList_match_auto,
                    tableIndex
                )
            else:
                self.on_click_back()
                print('NoMatched')


    def handle_gameMode(self, result_data=None):  # 添加参数
        # 若信号携带参数，result_data会自动传入

        self.thread_pool.submit(
            self.match_Handler.handle_gameMode_match_auto,
            result_data
        )

    def handle_resetHome(self, result_data=None):  # 添加参数
        # 若信号携带参数，result_data会自动传入

        self.thread_pool.submit(
            self.match_Handler.handle_resetGame_match_auto,
            result_data
        )


    def handle_washCard(self, result_data=None):  # 添加参数
        # 若信号携带参数，result_data会自动传入

        self.thread_pool.submit(
            self.match_Handler.handle_washCard_match_auto,
            result_data
        )

    def handle_softwareUpdate(self, result_data=None):  # 添加参数
        # 若信号携带参数，result_data会自动传入

        self.thread_pool.submit(
            self.match_Handler.handle_software_match_auto,
            result_data
        )

    def handle_lineChange(self, result_data=None):  # 添加参数
        # 若信号携带参数，result_data会自动传入

        self.thread_pool.submit(
            self.match_Handler.handle_lineChange_match_auto,
            result_data
        )

    def handle_opt(self, result_data=None):  # 添加参数
        # 若信号携带参数，result_data会自动传入

        self.thread_pool.submit(
            self.match_Handler.handle_opt_match_auto,
            result_data,

        )

    def clickTest(self, result_data=None, Client=None):
        """处理点击测试操作"""
        
        self.on_click_back()
        time.sleep(1)
        self.on_click_back()
        time.sleep(1)
        self.on_click_home()
        time.sleep(2)
        self.on_click_home()
        time.sleep(5)
        self.client.control.click(910, 1690, times=3)  # 点击桌面微信图标
        time.sleep(5)
        self.client.control.click(492, 390, 0.3)  # 选择联系人
        time.sleep(2)
        self.client.control.click(492, 2142, 0.3)  # 点击微信输入框
        time.sleep(2)
        self.client.control.click(951, 1870, 0.3)  # 点击L字母
        time.sleep(1)
        self.client.control.click(972, 1360, 0.3)  # 点击发送
        time.sleep(0.5)
        self.on_click_back()
        time.sleep(1)
        self.on_click_back()
        time.sleep(1)
        self.on_click_home()

    def on_choice(self):
        if self.radio1.isChecked():
            self.stair=StairsClass.StaircaseBettingSystem(self.baseBetList)
            print('负追 Start')
        if self.radio2.isChecked():
            self.stair = StairsClass.StaircaseBettingSystem(self.sameBetList)
            print('Same Start')



    def update_total_match_error(self, error_msg):
        """处理匹配错误"""
        self.lineChange_matching_error_label.setText(error_msg)
        self.gameMode_matching_error_label.setText(error_msg)
        print(f"匹配错误: {error_msg}")

    def update_win_match_result(self, result):
        """处理匹配结果"""
        # 保存匹配结果
        if len(result.get('match_positions')):
            self.win_confidence_text.setText(
                "{:.4f}".format(result['match_positions'][0]['confidence'])
            )
            self.winCount += 1
            self.betcolor=self.betcolor  # 维持下注bank or player
            self.win_matching_error_label.setText(f"\nwin匹配次数: {result['match_count']},{self.winCount}")
            self.stair.update(True)
            #self.stair.update_sj(False)
            self.lastWin=True
            self.lossIndex= 0
            self.nextBetMount=self.stair.get_bet()
            #self.nextColor = self.stair.get_bet_sequence()
            print(self.nextBetMount,self.stair.current_level,self.stair.current_level,self.timelabel.text())
            self.lastLoss=False
            self.lastFair=False
        # # 清空错误信息
        else:
            self.win_matching_error_label.setText('无WIN匹配')

    def update_loss_match_result(self, result):
        """处理匹配结果"""
        # 保存匹配结果
        if len(result.get('match_positions')):
            self.loss_confidence_text.setText(
                "{:.4f}".format(result['match_positions'][0]['confidence'])
            )
            self.lossCount += 1
            self.betcolor = 1 - self.betcolor # 切换下注bank or player
            self.lossIndex += 1
            self.loss_matching_error_label.setText(f"\nLoss匹配次数: {result['match_count']},{self.lossCount}")
            #self.stair.update_sj(True)
            self.stair.update(False)
            self.lastWin = False

            self.nextBetMount = self.stair.get_bet()

            print(self.nextBetMount, self.stair.current_level, self.stair.current_level,self.timelabel.text())
            self.lastLoss = True
            self.lastFair = False
        # # 清空错误信息
        else:
            self.loss_matching_error_label.setText('无LOSS匹配')

    def update_fair_match_result(self, result):
        """处理匹配结果"""
        # 保存匹配结果
        if len(result.get('match_positions')):
            self.fair_confidence_text.setText(
                "{:.4f}".format(result['match_positions'][0]['confidence'])
            )
            self.fairCount += 1
            self.fair_matching_error_label.setText(f"\nfair匹配次数: {result['match_count']},{self.fairCount}")
            self.lastWin = False
            self.lastLoss = False
            self.lastFair = True

        # # 清空错误信息
        else:
            self.fair_matching_error_label.setText('无fair匹配')

    def update_betBegin_match_result(self, result):
        """处理匹配结果"""
        # 保存匹配结果
        if len(result.get('match_positions')):
            self.betBegin_confidence_text.setText(
                "{:.4f}".format(result['match_positions'][0]['confidence'])
            )
            self.betBegin_matching_error_label.setText(f"匹配次数: {result['match_count']}")
            self.betBegin_flag = True
        # # 清空错误信息
        else:
            self.betBegin_matching_error_label.setText('betBegin')

    def update_gameMode_match_result(self, result):
        """处理匹配结果"""
        # 保存匹配结果
        if len(result.get('match_positions')):
            self.gameMode_confidence_text.setText(
                "{:.4f}".format(result['match_positions'][0]['confidence'])
            )
            self.gameMode_matching_error_label.setText(f"匹配次数: {result['match_count']}")
            self.gameMode_flag=True
        # # 清空错误信息
        else:
            self.gameMode_matching_error_label.setText('选择经典')

    def update_opt_match_result(self, result):
        """处理匹配结果"""
        # 保存匹配结果
        if len(result.get('match_positions')):
            self.opt_confidence_text.setText(
                "{:.4f}".format(result['match_positions'][0]['confidence'])
            )
            self.opt_matching_error_label.setText(f"匹配次数: {result['match_count']}")
            self.opt_flag=True
        # # 清空错误信息
        else:
            self.opt_matching_error_label.setText('选择JY真人')


    def update_software_match_result(self, result):
        pass

    def update_lineChange_match_result(self, result):
        """处理匹配结果"""
        # 保存匹配结果
        if len(result.get('match_positions')):
            self.lineChange_confidence_text.setText(
                "{:.4f}".format(result['match_positions'][0]['confidence'])
            )
            self.lineChange_matching_error_label.setText(f"匹配次数: {result['match_count']}")
            self.lineChange_flag=True
        # # 清空错误信息
        else:
            self.lineChange_matching_error_label.setText('选择经典')

    def update_tableList_match_result(self, result):
        """处理匹配结果"""
        # 保存匹配结果
        if len(result.get('match_positions')):
            self.tableList_confidence_text.setText(
                "{:.4f}".format(result['match_positions'][0]['confidence'])
            )

            self.tableList_matching_error_label.setText(f"匹配次数: {result['match_count']}")
            self.tableList_flag=True
        # # 清空错误信息
        else:
            self.tableList_matching_error_label.setText('选择旗舰')

    def update_check_cash(self, text):
        """处理现金输入更新，包含健壮的错误处理"""
        try:
            num_float = float(text.replace(',', ''))
        except ValueError:
            print("无效格式！需确保字符串为数字+逗号格式")
        try:
            # 转换为浮点数并保留两位小数
            new_cash = round(float(num_float), 2)
            self.cash = new_cash
            self.cashtext.setText(f"{new_cash:.2f}")
            self.cashtextupdate_count += 1
            self.cash_goal = 30*self.base
            if self.cashtextupdate_count == 1:
                 self.cashBet=int(new_cash+self.cash_goal)
                 self.bet_cash_text.setText(f'{self.cashBet}')
            # 格式化显示
            # 目标金额检测函数
            # 检查是否达到停止服务的阈值
            elif round(self.cashBet * 1, 2)+6000 > new_cash >= self.cashBet and self.cashtextupdate_count > 1:
                self.cashBet=int(self.cashBet+self.cash_goal)  #新目标
                self.bet_cash_text.setText(f'{self.cashBet}')
                self.thread_pool.submit(self.sendingWechatWin)
                self.stop_server()
                self.mtimer_Work.start(1000*60*1)
            elif round(self.cashBet-60*self.base, 2)-6000 < new_cash < round(self.cashBet-60*self.base, 2) and self.cashtextupdate_count > 1:
                self.bet_cash_text.setText(f'亏损超过30%，暂停')
                #self.cashBet=int(self.cashBet-self.cash_goal)  #新目标
                self.cashtextupdate_count=0
                self.thread_pool.submit(self.sendingWechatLoss)
                #开始计时1小时,暂停游戏
                self.stop_server()
                self.htimer_fail.start(1000*60*60)


        except (ValueError, TypeError):
            # 处理无效输入情况
            error_msg = f"无效输入: '{text}'，已重置为0"
            print(error_msg)
            # 重置为安全值
            self.cash = 0.0
            self.cashtext.setText("0.00")  # 明确显示默认值
            QMessageBox.warning(self, "输入错误", "请输入有效的数字金额！")

    def sendingWechatWin(self):
        self.on_click_back()
        time.sleep(1)
        self.on_click_back()
        time.sleep(1)
        self.on_click_home()
        time.sleep(2)
        self.on_click_home()
        time.sleep(5)
        self.client.control.click(910, 1690, times=3)  # 点击桌面微信图标
        time.sleep(5)
        self.client.control.click(492, 390, 0.3)  # 选择联系人
        time.sleep(2)
        self.client.control.click(492, 2142, 0.3)  # 点击微信输入框
        time.sleep(1)
        self.client.control.click(175, 1675, 0.3)  # 点击L字母
        time.sleep(1)
        self.client.control.click(972, 1360, 0.3)  # 点击发送
        time.sleep(1)
        self.on_click_back()
        time.sleep(1)
        self.on_click_back()
        time.sleep(1)
        self.on_click_home()

    def sendingWechatLoss(self):
        self.on_click_back()
        time.sleep(1)
        self.on_click_back()
        time.sleep(1)
        self.on_click_home()
        time.sleep(2)
        self.on_click_home()
        time.sleep(5)
        self.client.control.click(910, 1690, times=3)  # 点击桌面微信图标
        time.sleep(5)
        self.client.control.click(492, 390, 0.3)  # 选择联系人
        time.sleep(2)
        self.client.control.click(492, 2142, 0.3)  # 点击微信输入框
        time.sleep(2)
        self.client.control.click(951, 1880, 0.3)  # 点击L字母
        time.sleep(1)
        self.client.control.click(972, 1360, 0.3)  # 点击发送
        time.sleep(0.5)
        self.on_click_back()
        time.sleep(1)
        self.on_click_back()
        time.sleep(1)
        self.on_click_home()

    def updatewidget3(self):
        time1=QDateTime.currentDateTime()
        timedisplay=time1.toString('yyyy-MM-dd hh:mm:ss dddd')
        self.timelabel.setText(timedisplay)



    def resetWorking(self):
        subprocess.run(
            ["adb", "shell", "settings", "put", "system", "screen_brightness", "0"],
            check=False,
            timeout=10
        ) #关闭背光
          #返回桌面
        self.on_click_home()
        time.sleep(1)
        self.on_click_back()
        time.sleep(1)
        self.on_click_home()
        time.sleep(1)
          #重启服务
        self.start_work()



    def reset_fail_Working(self):
        subprocess.run(
            ["adb", "shell", "settings", "put", "system", "screen_brightness", "0"],
            check=False,
            timeout=10
        )
        # self.cash_goal=30*self.base
        # self.cashBet=self.cash+self.cash_goal #新目标
        # 关闭背光
        self.cashtextupdate_count=0
        self.on_click_home()
        self.htimer_fail.stop()
        # 重启服务
        self.start_work()



    def threadingCheckWorking(self):
        self.thread_pool.submit(self.checkWorking)
    #不是正常工作状态就停止
    def checkWorking(self):
        if self.winCount==self.lastWinCount and self.lossCount==self.lastLossCount:
            print('is not Working,Restart')
            self.stop_server()
            self.on_click_back()
            time.sleep(1)
            self.on_click_back()
            time.sleep(1)
            self.on_click_back()
            time.sleep(1)
            self.on_click_back()
            time.sleep(5)
            self.on_click_home()
            time.sleep(1)
            self.start_work()

        else:
            print('is Working')
            self.lastWinCount = self.winCount
            self.lastLossCount = self.lossCount


    def connectDevice(self):
        self.client.add_listener(scrcpy.EVENT_INIT, self.on_init)
        self.client.add_listener(scrcpy.EVENT_FRAME, self.on_frame)
        self.client.start()


    def disconnectDevice(self):
        print('disconnectDevices')
        self.client.stop()
        self.ocr_thread.safe_stop()
        self.lineChange_thread.stop()
        self.win_loss_thread.stop()
        self.thread_pool.shutdown(wait=True)
        self.stop_server()
        self.destroy()

    def list_devices(self):
        self.serialtext.clear()
        items = [i.serial for i in adb.device_list()]
        if len(items)>0:
            self.serialtext.setText(items[0])
        else:
            self.serialtext.setText(None)
        return items


    def choose_device(self, device):
        if device not in self.devices:
            msgBox = QMessageBox()
            msgBox.setText(f"Device serial [{device}] not found!")
            msgBox.exec()
            return
        self.serialtext.setText(device)
        # Restart service
        if getattr(self, "client", None):
            self.client.stop()
            self.client.device = adb.device(serial=device)
    def on_init(self):
        self.setWindowTitle(f"连接成功: {self.client.device_name}")
    def toggle_video_display(self, state):
    
        if state == 2:  # Qt.Checked
            # Video should be displayed
            # If we have a current frame, update the display
            if hasattr(self, 'current_frame') and self.current_frame is not None:
                ratio = self.max_width / max(self.client.resolution)
                image = QImage(
                    self.current_frame,
                    self.current_frame.shape[1],
                    self.current_frame.shape[0],
                    self.current_frame.shape[1] * 3,
                    QImage.Format.Format_BGR888,
                )
                pix = QPixmap.fromImage(image)
                pix.setDevicePixelRatio(1/ratio)
                self.screen1.setPixmap(pix)
        else:  # Qt.Unchecked
            # Clear the display when checkbox is unchecked
            self.screen1.clear()
            self.screen1.setText('视频流已隐藏')
    def on_frame(self, frame):
        app.processEvents()
        if frame is not None:
            ratio = self.max_width / max(self.client.resolution)
            # 每帧线路检测
            self.frame_view = frame[:]
            self.lineChange_thread.set_current_frame(self.frame_view)
            self.win_loss_thread.set_current_frame(self.frame_view)
            # Only update the video display if checkbox is checked
            if self.video_display_checkbox.isChecked():
                image = QImage(
                    frame,
                    frame.shape[1],
                    frame.shape[0],
                    frame.shape[1] * 3,
                    QImage.Format.Format_BGR888,
                )
                pix = QPixmap.fromImage(image)
                pix.setDevicePixelRatio(1/ratio)
                self.screen1.setPixmap(pix)
            else:
                # Clear the display when checkbox is unchecked
                self.screen1.clear()
                self.screen1.setText('视频流已隐藏')
    








    def on_click_save(self):
        savepic=self.screen1.pixmap()
        if savepic:
            savepic.save('screenshot.png')


    def closeEvent(self, _):
        self.client.stop()
        self.alive = False



    def on_click_home(self):
        self.client.control.keycode(scrcpy.KEYCODE_HOME, scrcpy.ACTION_DOWN)
        self.client.control.keycode(scrcpy.KEYCODE_HOME, scrcpy.ACTION_UP)

    def on_click_back(self):
        self.client.control.back_or_turn_screen_on(scrcpy.ACTION_DOWN)
        self.client.control.back_or_turn_screen_on(scrcpy.ACTION_UP)

    def on_mouse_event(self, action=scrcpy.ACTION_DOWN):
        def handler(evt: QMouseEvent):
            focused_widget = QApplication.focusWidget()
            if focused_widget is not None:
                focused_widget.clearFocus()
            ratio = self.max_width / max(self.client.resolution)
            self.client.control.touch(
                evt.position().x() / ratio, evt.position().y() / ratio, action
            )

        return handler

    def on_key_event(self, action=scrcpy.ACTION_DOWN):
        def handler(evt: QKeyEvent):
            code = self.map_code(evt.key())
            if code != -1:
                self.client.control.keycode(code, action)

        return handler

    def map_code(self, code):
        """
        Map qt keycode ti android keycode

        Args:
            code: qt keycode
            android keycode, -1 if not founded
        """

        if code == -1:
            return -1
        if 48 <= code <= 57:
            return code - 48 + 7
        if 65 <= code <= 90:
            return code - 65 + 29
        if 97 <= code <= 122:
            return code - 97 + 29

        hard_code = {
            32: scrcpy.KEYCODE_SPACE,
            16777219: scrcpy.KEYCODE_DEL,
            16777248: scrcpy.KEYCODE_SHIFT_LEFT,
            16777220: scrcpy.KEYCODE_ENTER,
            16777217: scrcpy.KEYCODE_TAB,
            16777249: scrcpy.KEYCODE_CTRL_LEFT,
        }
        if code in hard_code:
            return hard_code[code]

        print(f"Unknown keycode: {code}")
        return -1
#app=QApplication()



class Logger:
    def __init__(self, filename="Default.log", stream=sys.stdout):
        self.terminal = stream
        self.log = open(filename, "a", encoding="utf-8")

    def write(self, message):
        self.terminal.write(message)
        self.log.write(message)

    def flush(self):
        self.terminal.flush()
        self.log.flush()



if __name__ == "__main__":

    m=Win()
    m.move(0,0)
    m.show()
    m.client.start()
    app.exec()
