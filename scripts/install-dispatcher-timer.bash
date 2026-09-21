#!/usr/bin/bash
set -euo pipefail
IFS=$'\n\t'

# install-dispatcher-timer.bash - Installs and enables systemd user timer for Contra post dispatcher

USER_SYSTEMD_DIR="${HOME}/.config/systemd/user"
SERVICE_NAME="contra-community-dispatcher.service"
TIMER_NAME="contra-community-dispatcher.timer"

mkdir -p "${USER_SYSTEMD_DIR}"

cat > "${USER_SYSTEMD_DIR}/${SERVICE_NAME}" << 'EOF'
[Unit]
Description=Contra Community Forensic Post Dispatcher
After=network-online.target

[Service]
Type=oneshot
WorkingDirectory=/home/renich/ai/contra
ExecStart=/home/renich/ai/contra/scripts/dispatch-forensic-post.bash next
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=default.target
EOF

cat > "${USER_SYSTEMD_DIR}/${TIMER_NAME}" << 'EOF'
[Unit]
Description=Hourly Contra Community Forensic Post Dispatcher (09:00-16:00 CST)

[Timer]
OnCalendar=*-*-* 09..16:00:00
Persistent=false

[Install]
WantedBy=timers.target
EOF

echo "[*] Reloading systemd user daemon..."
systemctl --user daemon-reload

echo "[*] Enabling and starting ${TIMER_NAME}..."
systemctl --user enable --now "${TIMER_NAME}"

echo "[✓] Timer successfully activated:"
systemctl --user list-timers "${TIMER_NAME}"
