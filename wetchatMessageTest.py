import uiautomator2 as u2
import time

# 连接设备（通过adb设备ID或IP）
d = u2.connect("emulator-5554")


def send_wechat_message(contact, message):
    # 启动微信
    d.app_start("com.tencent.mm")
    d(text="微信").wait(timeout=10)  # 等待主界面加载

    # 点击搜索框并输入联系人
    d(resourceId="com.tencent.mm:id/fcn").click()
    d.send_keys('敏敏敏', clear=True)
    time.sleep(1)

    # 进入聊天窗口
    d(text='敏敏敏').click()
    time.sleep(2)

    # 输入并发送消息
    d(resourceId="com.tencent.mm:id/al_").send_keys(message)
    d(resourceId="com.tencent.mm:id/al6").click()  # 发送按钮


# 示例：向文件传输助手发送消息
send_wechat_message("文件传输助手", "自动化测试完成！")  