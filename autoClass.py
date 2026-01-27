# 在文件开头添加必要的导入
from PySide6.QtCore import QMutex, QWaitCondition, QMutexLocker


# 在Win类中添加以下实现
class OperationState:
    """线程同步状态管理器"""

    def __init__(self):
        self.mutex = QMutex()  # 互斥锁保护共享状态

        self.win_loss_mutex=QMutex()
        self.cond = QWaitCondition()  # 条件变量控制线程阻塞 操作类与匹配类复用
        self.win_loss_cond=QWaitCondition()
        self.is_operating = False  # 标记操作类是否正在运行
        self.is_betting=False       #标记是否开始Beting


class OperationTool:
    """执行PyAutoGUI操作并控制线程状态"""

    def __init__(self, state_manager):
        self.state = state_manager

    def execute_operation_back(self):
        """执行操作并控制线程状态"""
        try:
            # 1. 锁定状态并暂停监听线程 [8](@ref)
            with QMutexLocker(self.state.mutex):
                self.state.is_operating = True
                print("⏸️中断所有")

            # 2. 执行PyAutoGUI操作（示例操作）
                print('No operation ,PYAUTOGUI example')

            # 这里添加您的实际操作逻辑

        except Exception as e:
            print(f"❌ 操作执行出错: {str(e)}")
        finally:
            # 3. 恢复监听线程 [2,8](@ref)
            with QMutexLocker(self.state.mutex):
                self.state.is_operating = False
                self.state.cond.wakeAll()  # 唤醒所有阻塞的线程
                print("▶️ 恢复模板匹配线程，操作执行完毕！")


