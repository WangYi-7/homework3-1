#!/usr/bin/env python3
import rospy
import actionlib  # 补充缺失的 actionlib 导入（原代码漏写）
from my_class_pkg.msg import MyActionAction, MyActionGoal, MyActionResult, MyActionFeedback

def feedback_cb(feedback):
    rospy.loginfo('Progress: {}'.format(feedback.progress))

if __name__ == '__main__':
    rospy.init_node('my_client')
    client = actionlib.SimpleActionClient('my_action', MyActionAction)
    client.wait_for_server()
    
    # 创建动作目标
    goal = MyActionGoal()
    goal.object_name = 'world'  # 修正断行，拆分错误的连写代码
    rospy.loginfo('Sending goal...')
    
    # 发送目标并等待结果
    client.send_goal(goal, feedback_cb=feedback_cb)
    client.wait_for_result()
    
    # 输出结果
    result = client.get_result()
    if result.success:
        rospy.loginfo('Action succeeded')
    else:
        rospy.loginfo('Action failed')  # 补充缺失的右括号
