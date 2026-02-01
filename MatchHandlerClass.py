import subprocess
from PySide6.QtCore import Slot,QObject,QMutexLocker
import time
import random



class TemplateMatchingHandler(QObject):
    """处理模板匹配结果的槽函数类"""
    def __init__(self,state_manager,Client,Base):
        super().__init__()
        self.state=state_manager
        self.client=Client
        self.ratio_auto=2.63
        self.base=Base

    @Slot(dict)
    def handle_lineChange_match_auto(self, result_data: dict):
        """处理线路切换模板匹配结果的槽函数"""
        #print("\n🔹 线路切换模板匹配成功!")
        #self._print_match_details(result_data)
        try:
            # 1. 锁定状态并暂停监听线程 [8](@ref)
            with QMutexLocker(self.state.mutex):
                self.state.is_operating = True
                print("⏸️ 暂停模板匹配线程，开始执行操作...")


            # 2. 执行PyAutoGUI操作（示例操作）
            self.client.control.click(650, 1200,
                                      duration=0.1, times=1)
            self.client.control.click(650, 1200,
                                      duration=0.1, times=1)

            self.client.control.click(650,1200,
                                      duration=0.1,times=1)
            time.sleep(random.randint(1,5))

            # 这里添加您的实际操作逻辑

        except Exception as e:
            print(f"❌ 操作执行出错: {str(e)}")
        finally:
            # 3. 恢复监听线程 [2,8](@ref)
            with QMutexLocker(self.state.mutex):
                self.state.is_operating = False
                self.state.cond.wakeAll()  # 唤醒所有阻塞的线程
                print("▶️ 恢复模板匹配线程，操作执行完毕！")

    @Slot(dict)
    def handle_gameMode_match_auto(self, result_data: dict):
        """处理游戏模式模板匹配结果的槽函数"""
        print("\n🎮 游戏模式模板匹配成功!")
        #self._print_match_details(result_data)
        try:
            # 1. 锁定状态并暂停监听线程 [8](@ref)
            with QMutexLocker(self.state.mutex):
                self.state.is_operating = True
                print("⏸️ 暂停模板匹配线程，开始执行操作...")
            #(np.int64(60), np.int64(469))

            # 2. 执行PyAutoGUI操作（示例操作）
            time.sleep(1)
            self.client.control.click(210,615,times=1)
            time.sleep(5)
            self.client.control.click(320, 1520, times=1)
            time.sleep(15)
            self.client.control.click(920,740,times=1)
            time.sleep(4)
            if random.randint(0,1):
                self.client.control.click(328,960, times=1)
                #选择旗舰厅
            else:
                self.client.control.click(135, 960, times=1)
                #选择全部厅
            time.sleep(1)
            self.client.control.click(753, 1600, times=1)
            time.sleep(1)
            self.client.control.click(545, 2050, times=1)
            time.sleep(5)


            # 这里添加您的实际操作逻辑

        except Exception as e:
            print(f"❌ 操作执行出错: {str(e)}")
        finally:
            # 3. 恢复监听线程 [2,8](@ref)
            with QMutexLocker(self.state.mutex):
                self.state.is_operating = False
                self.state.cond.wakeAll()  # 唤醒所有阻塞的线程
                print("▶️ 恢复模板匹配线程，操作执行完毕！")

    @Slot(dict)
    def handle_tableList_match_auto(self,tableIndex):
        """处理表格列表模板匹配结果的槽函数"""
        print("\n📊 表格列表模板匹配成功!")
        #self._print_match_details(result_data)
        try:
            # 1. 锁定状态并暂停监听线程 [8](@ref)
            with QMutexLocker(self.state.mutex):
                self.state.is_operating = True
                print("⏸️ 暂停模板匹配线程，开始执行操作...")

            # 2. 执行PyAutoGUI操作（示例操作）
            # time.sleep(1)
            # self.client.control.click(920,740,times=1)
            # time.sleep(4)
            # self.client.control.click(328,960, times=1)
            # time.sleep(1)
            # self.client.control.click(753, 1600, times=1)
            # time.sleep(1)
            # self.client.control.click(545, 2050, times=1)
            # time.sleep(1)
            # self.client.control.swipeTo(800,1600,800,1200,duration=0.2)
            # time.sleep(1)
            # self.client.control.click(400*random.randint(1,2), 900, times=1)
            # time.sleep(5)
            if tableIndex==0:
                print(f'tableIndex{tableIndex}')
                self.client.control.click(290, 920, times=1)
            elif tableIndex==1:
                self.client.control.click(795, 950, times=1)
            elif tableIndex==2:
                print(f'tableIndex{tableIndex}')
                self.client.control.click(290, 1520, times=1)
            elif tableIndex==3:
                print(f'tableIndex{tableIndex}')
                self.client.control.click(795, 1520, times=1)
            else:
                self.client.control.click(815,2300,times=1)
            # 这里添加您的实际操作逻辑
        except Exception as e:
            print(f"❌ 操作执行出错: {str(e)}")
        finally:
            # 3. 恢复监听线程 [2,8](@ref)
            with QMutexLocker(self.state.mutex):
                self.state.is_operating = False
                self.state.cond.wakeAll()  # 唤醒所有阻塞的线程
                print("▶️ 恢复模板匹配线程，操作执行完毕！")


    @Slot(dict)
    def handle_betBegin_match_auto(self, result_data: dict,betMount : int,betColor : int) :
        """处理下注开始模板匹配结果的槽函数"""
        #print("\n💰 下注开始模板匹配成功!")
        #self._print_match_details(result_data)
        try:
            # 1. 锁定状态并暂停监听线程 [8](@ref)
            with QMutexLocker(self.state.mutex):
                self.state.is_operating = True
                #print("⏸️ 暂停模板匹配线程，开始执行操作...")
            with QMutexLocker(self.state.win_loss_mutex):
                self.state.is_betting=True
                #print("🦉暂停线程，开始执行操作...")
            # 2. 执行PyAutoGUI操作（示例操作）
            #     [[1, 2, 3, 4, 5],  # 第一层基码序列
            #      [2, 4, 6, 8, 10],  # 第二层基码序列
            #      [3, 6, 9, 12, 15]]  # 第三层基码序列

                if betMount==1:
                    time.sleep(0.3)
                    #选择100
                    self.client.control.click(531, 1553, times=1)
                    time.sleep(0.5)
                    #选择P or B
                    if not betColor:
                        time.sleep(0.5)
                        self.client.control.click(204,1286,times=betMount,duration=0.1)
                        print(f'bet {betMount*self.base}')
                    else:
                        time.sleep(0.5)
                        self.client.control.click(880,1281,times=betMount,duration=0.1)
                        print(f'bet {betMount * self.base}')
                    time.sleep(0.5)
                    #确认BET
                    self.client.control.click(888,1447,times=2)
                    time.sleep(0.5)
                elif betMount==2:
                    time.sleep(0.3)
                    #选择100
                    self.client.control.click(531, 1553, times=1)
                    time.sleep(0.5)
                    #选择P or B
                    if not betColor:
                        time.sleep(0.5)
                        self.client.control.click(204,1286,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        print(f'bet {betMount*self.base}')
                    else:
                        time.sleep(0.5)
                        self.client.control.click(880,1281,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        print(f'bet {betMount * self.base}')
                    time.sleep(0.5)
                    #确认BET
                    self.client.control.click(888,1447,times=2)
                    time.sleep(0.5)
                elif betMount==3:
                    time.sleep(0.3)
                    #选择100
                    self.client.control.click(531, 1553, times=1)
                    time.sleep(0.5)
                    #选择P or B
                    if not betColor:
                        time.sleep(0.5)
                        self.client.control.click(204,1286,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        print(f'bet {betMount*self.base}')
                    else:
                        time.sleep(0.5)
                        self.client.control.click(880,1281,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        print(f'bet {betMount * self.base}')
                    time.sleep(0.5)
                    #确认BET
                    self.client.control.click(888,1447,times=2)
                    time.sleep(0.5)
                elif betMount==8:
                    time.sleep(0.3)
                    #选择100
                    self.client.control.click(531, 1553, times=1)
                    time.sleep(0.5)
                    #选择P or B
                    if not betColor:
                        time.sleep(0.5)
                        self.client.control.click(204,1286,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        print(f'bet {betMount*self.base}')
                    else:
                        time.sleep(0.5)
                        self.client.control.click(880,1281,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        print(f'bet {betMount * self.base}')
                    time.sleep(0.5)
                    # double
                    self.client.control.click(553, 1447, times=1)
                    time.sleep(0.5)
                    # double
                    self.client.control.click(553, 1447, times=1)
                    time.sleep(0.5)
                    #确认BET
                    self.client.control.click(888,1447,times=2)
                    time.sleep(0.5)
                elif betMount==4:
                    time.sleep(0.3)
                    #选择100
                    self.client.control.click(531, 1553, times=1)
                    time.sleep(0.5)
                    #选择P or B
                    if not betColor:
                        time.sleep(0.5)
                        self.client.control.click(204,1286,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        print(f'bet {betMount*self.base}')
                    else:
                        time.sleep(0.5)
                        self.client.control.click(880,1281,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        print(f'bet {betMount * self.base}')
                    time.sleep(0.5)
                    # double
                    self.client.control.click(553, 1447, times=1)
                    time.sleep(0.5)
                    #确认BET
                    self.client.control.click(888,1447,times=2)
                    time.sleep(0.5)
                elif betMount==8:
                    time.sleep(0.3)
                    #选择100
                    self.client.control.click(531, 1553, times=1)
                    time.sleep(0.5)
                    #选择P or B
                    if not betColor:
                        time.sleep(0.5)
                        self.client.control.click(204,1286,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        print(f'bet {betMount*self.base}')
                    else:
                        time.sleep(0.5)
                        self.client.control.click(880,1281,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        print(f'bet {betMount * self.base}')
                    time.sleep(0.5)
                    # double
                    self.client.control.click(553, 1447, times=1)
                    time.sleep(0.5)
                    # double
                    self.client.control.click(553, 1447, times=1)
                    time.sleep(0.5)
                    #确认BET
                    self.client.control.click(888,1447,times=2)
                    time.sleep(0.5)
                elif betMount==9:
                    time.sleep(0.3)
                    #选择100
                    self.client.control.click(531, 1553, times=1)
                    time.sleep(0.5)
                    #选择P or B
                    if not betColor:
                        time.sleep(0.5)
                        self.client.control.click(204,1286,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        print(f'bet {betMount*self.base}')
                    else:
                        time.sleep(0.5)
                        self.client.control.click(880,1281,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        print(f'bet {betMount * self.base}')
                    time.sleep(0.5)
                    #确认BET
                    self.client.control.click(888,1447,times=2)
                    time.sleep(0.5)
                elif betMount==5:
                    time.sleep(0.3)
                    #选择100
                    self.client.control.click(531, 1553, times=1)
                    time.sleep(0.5)
                    #选择P or B
                    if not betColor:
                        time.sleep(0.5)
                        self.client.control.click(204,1286,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        print(f'bet {betMount*self.base}')
                    else:
                        time.sleep(0.5)
                        self.client.control.click(880,1281,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        print(f'bet {betMount * self.base}')

                    time.sleep(0.5)
                    #确认BET
                    self.client.control.click(888,1447,times=2)
                    time.sleep(0.5)
                elif betMount == 10:
                    time.sleep(0.3)
                    # 选择100
                    self.client.control.click(531, 1553, times=1)
                    time.sleep(0.5)
                    # 选择P or B
                    if random.randint(0, 1):
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        print(f'bet {betMount * self.base}')
                    else:
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        print(f'bet {betMount * self.base}')
                    # double
                    time.sleep(0.5)
                    self.client.control.click(553, 1447, times=1)
                    time.sleep(0.5)
                    # 确认BET
                    self.client.control.click(888, 1447, times=2)
                    time.sleep(0.5)
                elif betMount==11:
                    time.sleep(0.3)
                    #选择100
                    self.client.control.click(531, 1553, times=1)
                    time.sleep(0.5)
                    #选择P or B
                    if not betColor:
                        time.sleep(0.5)
                        self.client.control.click(204,1286,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        print(f'bet {betMount*self.base}')
                    else:
                        time.sleep(0.5)
                        self.client.control.click(880,1281,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        print(f'bet {betMount * self.base}')
                    time.sleep(0.5)
                    #确认BET
                    self.client.control.click(888,1447,times=2)
                    time.sleep(0.5)
                elif betMount==6:
                    time.sleep(0.3)
                    #选择100
                    self.client.control.click(531, 1553, times=1)
                    time.sleep(0.5)
                    #选择P or B
                    if not betColor:
                        time.sleep(0.5)
                        self.client.control.click(204,1286,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        print(f'bet {betMount*self.base}')
                    else:
                        time.sleep(0.5)
                        self.client.control.click(880,1281,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        print(f'bet {betMount * self.base}')
                    time.sleep(0.5)
                    # double
                    self.client.control.click(553, 1447, times=1)
                    time.sleep(0.5)
                    #确认BET
                    self.client.control.click(888,1447,times=2)
                    time.sleep(0.5)
                elif betMount == 12:
                    time.sleep(0.3)
                    # 选择100
                    self.client.control.click(531, 1553, times=1)
                    time.sleep(0.5)
                    # 选择P or B
                    if random.randint(0, 1):
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        print(f'bet {betMount * self.base}')
                    else:
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        print(f'bet {betMount * self.base}')
                    time.sleep(0.5)
                    # double
                    self.client.control.click(553, 1447, times=1)
                    time.sleep(0.5)
                    # double
                    self.client.control.click(553, 1447, times=1)
                    time.sleep(0.5)
                    # 确认BET
                    self.client.control.click(888, 1447, times=2)
                    time.sleep(0.5)
                elif betMount == 13:
                    time.sleep(0.3)
                    # 选择100
                    self.client.control.click(531, 1553, times=1)
                    time.sleep(0.5)
                    # 选择P or B
                    if random.randint(0, 1):
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        print(f'bet {betMount * self.base}')
                    else:
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        print(f'bet {betMount * self.base}')
                    time.sleep(0.5)
                    # 确认BET
                    self.client.control.click(888, 1447, times=2)
                    time.sleep(0.5)
                elif betMount==7:
                    time.sleep(0.3)
                    #选择100
                    self.client.control.click(531, 1553, times=1)
                    time.sleep(0.5)
                    #选择P or B
                    if not betColor:
                        time.sleep(0.5)
                        self.client.control.click(204,1286,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        print(f'bet {betMount*self.base}')
                    else:
                        time.sleep(0.5)
                        self.client.control.click(880,1281,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        print(f'bet {betMount * self.base}')
                    time.sleep(0.5)

                    time.sleep(0.5)
                    #确认BET
                    self.client.control.click(888,1447,times=2)
                    time.sleep(0.5)
                elif betMount==14:
                    time.sleep(0.3)
                    #选择100
                    self.client.control.click(531, 1553, times=1)
                    time.sleep(0.5)
                    #选择P or B
                    if not betColor:
                        time.sleep(0.5)
                        self.client.control.click(204,1286,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(553, 1447, times=1)

                        print(f'bet {betMount*self.base}')
                    else:
                        time.sleep(0.5)
                        self.client.control.click(880,1281,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(553, 1447, times=1)
                        print(f'bet {betMount * self.base}')
                    time.sleep(0.5)
                    #确认BET
                    self.client.control.click(888,1447,times=2)
                    time.sleep(0.5)
                elif betMount==15:
                    time.sleep(0.3)
                    #选择100
                    self.client.control.click(531, 1553, times=1)
                    time.sleep(0.5)
                    #选择P or B
                    if not betColor:
                        time.sleep(0.5)
                        self.client.control.click(204,1286,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(204, 1286, times=1, duration=0.1)
                        print(f'bet {betMount*self.base}')
                    else:
                        time.sleep(0.5)
                        self.client.control.click(880,1281,times=1,duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        # double
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        time.sleep(0.5)
                        self.client.control.click(553, 1447, times=1)
                        time.sleep(0.5)
                        self.client.control.click(880, 1281, times=1, duration=0.1)
                        print(f'bet {betMount * self.base}')
                    time.sleep(0.5)
                    #确认BET
                    self.client.control.click(888,1447,times=2)
                    time.sleep(0.5)

            # 这里添加您的实际操作逻辑

        except Exception as e:
            print(f"❌ 操作执行出错: {str(e)}")
        finally:
            # 3.
            with QMutexLocker(self.state.mutex):
                self.state.is_operating = False
                self.state.cond.wakeAll()
                #print("▶️ 恢复模板匹配线程，操作执行完毕！")
            with QMutexLocker(self.state.win_loss_mutex):    # 唤醒匹配阻塞的线程
                self.state.is_betting = False
                self.state.win_loss_cond.wakeAll()# 唤醒WIN or Loos阻塞的线程
                #print("🤖 恢复Win_or_loss线程，操作执行完毕！")

    @Slot(dict)
    def handle_opt_match_auto(self, result_data: dict):
        """处理操作模板匹配结果的槽函数"""
        #print("\n⚙️ 操作模板匹配成功!")
        #self._print_match_details(result_data)
        try:
            # 1. 锁定状态并暂停监听线程 [8](@ref)
            with QMutexLocker(self.state.mutex):
                self.state.is_operating = True
                #print("⏸️ 暂停模板匹配线程，开始执行操作...")

            # 2. 执行PyAutoGUI操作（示例操作）
            time.sleep(8)
            self.client.control.click(803, 2305, times=1)
            time.sleep(1)

            self.client.control.click(574,1135,times=1)
            time.sleep(3)

            self.client.control.click(370,1520, times=1)
            time.sleep(3)


            # 这里添加您的实际操作逻辑

        except Exception as e:
            print(f"❌ OPT操作执行出错: {str(e)}")
        finally:
            # 3. 恢复监听线程 [2,8](@ref)
            with QMutexLocker(self.state.mutex):
                self.state.is_operating = False
                self.state.cond.wakeAll()  # 唤醒所有阻塞的线程
                #print("▶️ 恢复模板匹配线程，操作执行完毕！")

    @Slot(dict)
    def handle_software_match_auto(self, result_data: dict):
        """处理操作模板匹配结果的槽函数"""
        #print("\n🎚️ 操作模板匹配成功!")
        #self._print_match_details(result_data)
        try:
            # 1. 锁定状态并暂停监听线程 [8](@ref)
            with QMutexLocker(self.state.mutex):
                self.state.is_operating = True
                #print("⏸️ 暂停模板匹配线程，开始执行操作...")

            # 2. 执行PyAutoGUI操作（示例操作）
            time.sleep(5)
            self.client.control.click(1012, 670, times=1)
            time.sleep(0.5)



            # 这里添加您的实际操作逻辑

        except Exception as e:
            print(f"❌ Software操作执行出错: {str(e)}")
        finally:
            # 3. 恢复监听线程 [2,8](@ref)
            with QMutexLocker(self.state.mutex):
                self.state.is_operating = False
                self.state.cond.wakeAll()  # 唤醒所有阻塞的线程
                #print("\n▶️ 恢复模板匹配线程，操作执行完毕！")

    def handle_washCard_match_auto(self, result_data: dict):
        """处理操作模板匹配结果的槽函数"""
        #print("\n🚿 操作模板匹配成功!")
        #self._print_match_details(result_data)
        try:
            # 1. 锁定状态并暂停监听线程 [8](@ref)
            with QMutexLocker(self.state.mutex):
                self.state.is_operating = True
                #print("⏸️ 暂停模板匹配线程，开始执行操作...")

            # 2. 执行PyAutoGUI操作（示例操作）
            self.client.control.click(800, 2290)
            time.sleep(10)


            # 这里添加您的实际操作逻辑

        except Exception as e:
            print(f"❌ WASH CARD操作执行出错: {str(e)}")
        finally:
            # 3. 恢复监听线程 [2,8](@ref)
            with QMutexLocker(self.state.mutex):
                self.state.is_operating = False
                self.state.cond.wakeAll()  # 唤醒所有阻塞的线程
                #print("\n▶️ 恢复模板匹配线程，操作执行完毕！")


    @Slot(str)
    def handle_error(self, error_msg: str):
        self.client.control.click(800, 2290)
        self.client.control.click(800, 2290)
        self.client.control.click(800, 2290)
        self.client.control.click(800, 2290)
        self.client.control.click(800, 2290)
        self.client.control.click(800, 2290)
        time.sleep(0.1)
        """处理错误信号的槽函数"""
        print(f"\n❌ 发生错误: {error_msg}")


    def handle_resetGame_match_auto(self, result_data: dict):
        """处理操作模板匹配结果的槽函数"""
        #print("\n👌👌ResetGameBegin")

        try:
            # 1. 锁定状态并暂停监听线程 [8](@ref)
            with QMutexLocker(self.state.mutex):
                self.state.is_operating = True
                #print("⏸️ 暂停模板匹配线程，开始执行操作...")

            # 2. 执行PyAutoGUI操作（示例操作）


            self.client.control.click(800, 2290)
            self.client.control.click(800, 2290)
            self.client.control.click(800, 2290)
            self.client.control.click(800, 2290)
            time.sleep(0.1)
            self.client.control.click(540, 2290)
            time.sleep(1)
            self.client.control.click(275, 2290)  #任务栏按钮
            time.sleep(0.5)
            self.client.control.click(550, 2100)  #清楚任务栏
            time.sleep(0.5)
            # self.client.control.swipeTo(960,1690,360,1690,0.1)
            # time.sleep(0.1)
            # self.client.control.swipeTo(960, 1690, 360, 1690,0.1)
            # time.sleep(0.1)
            # self.client.control.swipeTo(960, 1690, 360, 1690,0.1)
            # time.sleep(0.1)
            # self.client.control.swipeTo(960, 1690, 360, 1690,0.1)
            # time.sleep(0.1)
            # self.client.control.swipeTo(960, 1690, 360, 1690,0.1)
            time.sleep(5)
            self.client.control.click(650, 1450,0.3)
            time.sleep(5)
            subprocess.run(
                ["adb", "shell", "settings", "put", "system", "screen_brightness", "0"],
                check=False,
                timeout=10
            )

            #Client.control.swipe(200,300,200,100,1)
            # 这里添加您的实际操作逻辑

        except Exception as e:
            print(f"❌ 操作执行出错: {str(e)}")
        finally:
            # 3. 恢复监听线程 [2,8](@ref)
            with QMutexLocker(self.state.mutex):
                self.state.is_operating = False
                self.state.cond.wakeAll()  # 唤醒所有阻塞的线程
                #print("▶️ 恢复模板匹配线程，操作执行完毕！")



    def _print_match_details(self, result_data: dict):
        """打印匹配结果的详细信息"""
        print(f"模板名称: {result_data['template_name']}")
        print(f"匹配时间: {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(result_data['timestamp']))}")
        print(f"匹配次数: {result_data['match_count']}")

        # 打印所有匹配位置信息
        for i, location in enumerate(result_data['match_positions']):
            print(f"\n匹配位置 #{i + 1}:")
            print(f"  左上角坐标: ({location['top_left'][0]}, {location['top_left'][1]})")
            print(f"  右下角坐标: ({location['bottom_right'][0]}, {location['bottom_right'][1]})")
            print(f"  置信度: {location['confidence']:.4f}")

        print(f"截图已保存为: ./{result_data['template_name']}_{result_data['match_count']}.png")
        print("-" * 60)


