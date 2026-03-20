#!/usr/bin/env python3
import rospy
from my_class_pkg.srv import MyServiceMsg

# 初始化ROS客户端节点
rospy.init_node("my_service_client")

# 等待 my_service 服务可用（阻塞式等待，直到服务出现）
rospy.wait_for_service("my_service")

try:
    # 创建 my_service 服务的客户端代理
    client = rospy.ServiceProxy("my_service", MyServiceMsg)
    # 发送请求消息并获取响应（注意：Python中直接调用client即可，无需.call()）
    resp = client(2)
    # 打印响应结果
    rospy.loginfo("Service response: %d", resp.output)
except rospy.ServiceException as e:
    # 捕获服务调用失败的异常并打印
    rospy.logerr("Service call failed: %s", e)
