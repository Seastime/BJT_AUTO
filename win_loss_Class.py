from PySide6.QtCore import  Signal, QThread, QMutex, QMutexLocker


import cv2
import numpy as np
import time





class TemplateMatchingThread(QThread):
    """多模板匹配处理线程"""
    # 定义不同模板的匹配结果信号
    win_result = Signal(dict)
    loss_result = Signal(dict)
    #fair_result = Signal(dict)
    win_loss_error_occurred = Signal(str)  # 错误信号

    def __init__(self,
                 win_frame=None,
                 loss_frame=None,
                 fair_frame=None,
                 state_manager=None,
                 threshold=0.95,
                 nms_threshold=0.2,
                 parent=None):
        super().__init__(parent)
        self.threshold = threshold
        self.nms_threshold = nms_threshold
        self.state=state_manager
        self.running = False
        self.processing = False
        self.current_frame = None
        self.match_mutex = QMutex()

        # 存储所有模板及其相关信息[6,7](@ref)
        self.templates = {}

        # 初始化模板
        if win_frame is not None:
            self.add_template('win', win_frame)
        if loss_frame is not None:
            self.add_template('loss', loss_frame)
        # if fair_frame is not None:
        #     self.add_template('fair', fair_frame)

        # 记录每个模板的最后匹配时间（用于防止重复匹配）
        self.last_match_time = {name: 0 for name in self.templates.keys()}

    def add_template(self, name, template_path):
        """添加新模板到匹配列表[6](@ref)"""
        template = cv2.imread(template_path)
        if template is None:
            self.win_loss_error_occurred.emit(f"无法加载WIN_LOSS模板图片: {template_path}")
            return False

        # 存储模板及其相关信息[7](@ref)
        self.templates[name] = {
            'image': template,
            'height': template.shape[0],
            'width': template.shape[1],
            'matched_count': 0
        }
        self.last_match_time[name] = 0  # 初始化最后匹配时间
        print(f'{name}模板加载成功')
        return True

    def set_current_frame(self, frame):
        """设置要处理的当前帧（线程安全）"""
        with QMutexLocker(self.match_mutex):
            if frame is not None:
                self.current_frame = frame
                self.processing = True

    def run(self):
        self.running = True
        print('WIN_LOSS_匹配线程启动')

        while self.running:
            # 1. 统一锁顺序：先 state.mutex，后 match_mutex
            if self.state:
                with QMutexLocker(self.state.win_loss_mutex):  # 先获取状态锁
                    # 检查操作状态（带超时）
                    while self.state.is_betting and self.running:
                        print("🐌 Win_loss线程进入等待状态...")
                        self.state.win_loss_cond.wait(self.state.win_loss_mutex, 300)  # 超时300ms
                        if not self.running:
                            break

                    # 在 state.mutex 保护下获取帧锁 [1](@ref)
                    with QMutexLocker(self.match_mutex):  # 再获取帧锁
                        if self.current_frame is not None:
                            frame = self.current_frame  # 复制帧数据，避免主线程修改
                            self.current_frame = None
                            self.processing = False
                        else:
                            frame = None
            else:
                # 无状态管理器时直接获取帧
                with QMutexLocker(self.match_mutex):
                    if self.current_frame is not None:
                        frame = self.current_frame
                        self.current_frame = None
                        self.processing = False
                    else:
                        frame = None

            # 2. 无帧时休眠（已释放所有锁）
            if frame is None:
                self.msleep(50)
                continue

            # 记录当前时间（用于防止重复匹配）

            current_time = int(time.time())

            try:
                # 转换为灰度图（性能优化）[6](@ref)
                frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

                # 遍历所有模板进行匹配[7](@ref)
                for template_name, template_data in self.templates.items():
                    # 检查是否在冷却时间内（防止重复匹配）
                    if current_time - self.last_match_time[template_name] < 20:
                        continue

                    # 获取当前模板信息
                    template_img = template_data['image']
                    template_width = template_data['width']
                    template_height = template_data['height']

                    # 转换为灰度图
                    template_gray =cv2.cvtColor(template_img, cv2.COLOR_BGR2GRAY)

                    # 执行模板匹配（使用归一化互相关系数）[6](@ref)
                    result = cv2.matchTemplate(
                        frame_gray, template_gray, cv2.TM_CCOEFF_NORMED
                    )

                    # 找出所有超过阈值的匹配位置[7](@ref)
                    y_locs, x_locs = np.where(result >= self.threshold)

                    # 构建矩形框和置信度列表（用于NMS）
                    rects = []
                    confidences = []
                    for (x, y) in zip(x_locs, y_locs):
                        rects.append([x, y, template_width, template_height])
                        confidences.append(float(result[y, x]))

                    # 非极大值抑制（NMS）过滤重叠框[7](@ref)
                    locations = []
                    if len(rects) > 0:
                        indices = cv2.dnn.NMSBoxes(
                            rects, confidences, self.threshold, self.nms_threshold
                        )

                        # 处理不同版本的OpenCV返回格式
                        if hasattr(indices, 'flatten'):
                            indices = indices.flatten()
                        else:
                            indices = indices[:, 0] if len(indices) > 0 else []

                        # 构建最终匹配结果
                        for i in indices:
                            x, y, w, h = rects[i]
                            locations.append({
                                "top_left": (x, y),
                                "bottom_right": (x + w, y + h),
                                "confidence": confidences[i]
                            })

                    # 如果有匹配结果
                    if locations:
                        # 更新匹配计数
                        self.templates[template_name]['matched_count'] += 1
                        count = self.templates[template_name]['matched_count']

                        # 保存匹配的帧（调试用）
                        #filename = f'./{template_name}_{count}.png'

                        #cv2.imwrite(filename, frame)

                        # 更新最后匹配时间
                        self.last_match_time[template_name] = current_time

                        # 根据模板类型发送不同的信号[5](@ref)
                        result_data = {
                            "template_name": template_name,
                            "timestamp": current_time,
                            "match_positions": locations,
                            "match_count": count
                        }

                        if template_name == 'win':
                            self.win_result.emit(result_data)
                            print('win')
                        elif template_name == 'loss':
                            self.loss_result.emit(result_data)
                            print('loss')
                        # elif template_name == 'fair':
                        #     self.fair_result.emit(result_data)


                        print(f'{template_name}匹配成功，已暂停该模板60秒')

            except Exception as e:
                self.win_loss_error_occurred.emit(f"处理错误: {str(e)}")

            self.msleep(50)  # 短暂休眠减少CPU占用

    def stop(self):
        """安全停止线程"""
        self.running = False
        self.wait(500)  # 等待线程退出
        print('WIN_LOSS模板匹配线程已停止')

