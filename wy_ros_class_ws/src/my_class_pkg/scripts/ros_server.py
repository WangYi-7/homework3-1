#!/usr/bin/env python3
import rospy
from my_class_pkg.srv import MyServiceMsg

def handle_my_service(req):
    # 打印接收到的请求参数
    rospy.loginfo("Service request: %d", req.input)
    # 返回处理结果（输入值乘以2）
    return req.input * 2  

# 初始化ROS节点
rospy.init_node("my_service_server")
# 创建服务，服务名my_service，消息类型MyServiceMsg，处理函数handle_my_service
service = rospy.Service("my_service", MyServiceMsg, handle_my_service)
# 提示服务已准备就绪
rospy.loginfo("Ready to handle requests")
# 保持节点运行，等待服务请求
rospy.spin()
