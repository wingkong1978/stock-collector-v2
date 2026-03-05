#!/bin/bash
# OpenClaw 进程自动清理脚本
# 每30分钟运行一次，清理多余的 openclaw-gateway 进程

# 获取 systemctl 管理的主进程 PID
MAIN_PID=$(systemctl show openclaw --property=MainPID --value 2>/dev/null)

if [ -z "$MAIN_PID" ] || [ "$MAIN_PID" = "0" ]; then
    echo "[$(date)] 无法获取 OpenClaw 主进程 PID，跳过清理"
    exit 0
fi

# 获取主进程启动时间
MAIN_START=$(ps -o lstart= -p $MAIN_PID 2>/dev/null)

# 查找并杀死多余的进程
ps aux | grep "openclaw-gateway" | grep -v grep | while read line; do
    PID=$(echo $line | awk '{print $2}')
    START=$(ps -o lstart= -p $PID 2>/dev/null)
    
    # 如果不是主进程，则杀死
    if [ "$PID" != "$MAIN_PID" ]; then
        echo "[$(date)] 杀死多余进程 PID=$PID (启动时间: $START)"
        kill -15 $PID 2>/dev/null
        sleep 2
        # 如果还在，强制杀死
        if ps -p $PID > /dev/null 2>&1; then
            kill -9 $PID 2>/dev/null
        fi
    fi
done

# 记录当前进程数
COUNT=$(ps aux | grep "openclaw-gateway" | grep -v grep | wc -l)
echo "[$(date)] 清理完成，当前 openclaw-gateway 进程数: $COUNT"
