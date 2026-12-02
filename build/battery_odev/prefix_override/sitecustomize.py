import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/keremub/ros2_ws/AUV_BATTERY/install/battery_odev'
