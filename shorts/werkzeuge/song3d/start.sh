pgrep -f "bash alle.sh" >/dev/null || (setsid nohup bash alle.sh >> alle.log 2>&1 < /dev/null &)
