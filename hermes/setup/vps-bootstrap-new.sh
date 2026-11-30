#!/bin/bash
# One-shot Hostinger Plain OS bootstrap (run as root on new VPS)
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive

apt-get update -qq
apt-get install -y -qq ufw fail2ban git curl unattended-upgrades rsync python3 python3-venv

if ! id hermes &>/dev/null; then
  adduser --disabled-password --gecos "" hermes
  usermod -aG sudo hermes
fi
install -d -m 700 -o hermes -g hermes /home/hermes/.ssh
if [ -f /root/.ssh/authorized_keys ]; then
  install -m 600 -o hermes -g hermes /root/.ssh/authorized_keys /home/hermes/.ssh/authorized_keys
fi
printf '%s\n' 'hermes ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/hermes
chmod 440 /etc/sudoers.d/hermes
visudo -cf /etc/sudoers.d/hermes

if ! grep -q '^/swapfile' /etc/fstab 2>/dev/null; then
  fallocate -l 2G /swapfile
  chmod 600 /swapfile
  mkswap /swapfile
  swapon /swapfile
  echo '/swapfile none swap sw 0 0' >> /etc/fstab
fi

ufw allow OpenSSH
ufw allow 22/tcp
ufw --force enable || true

for key in PermitRootLogin PasswordAuthentication PubkeyAuthentication KbdInteractiveAuthentication; do
  case "$key" in
    PermitRootLogin) val=no ;;
    PasswordAuthentication|KbdInteractiveAuthentication) val=no ;;
    PubkeyAuthentication) val=yes ;;
  esac
  if grep -q "^#*${key}" /etc/ssh/sshd_config; then
    sed -i "s/^#*${key}.*/${key} ${val}/" /etc/ssh/sshd_config
  else
    echo "${key} ${val}" >> /etc/ssh/sshd_config
  fi
done
if [ -f /etc/ssh/sshd_config.d/50-cloud-init.conf ]; then
  sed -i 's/^PasswordAuthentication.*/PasswordAuthentication no/' /etc/ssh/sshd_config.d/50-cloud-init.conf
fi
sshd -t && systemctl reload ssh

mkdir -p /home/hermes/work /home/hermes/data /home/hermes/logs
chown -R hermes:hermes /home/hermes/work /home/hermes/data /home/hermes/logs
echo BOOTSTRAP_OK