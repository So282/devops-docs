# Настройка окружения

## Виртуальная машина

- ОС: Ubuntu Server 24.04 LTS
- Память: 2048 МБ, ядра: 2, диск: 25 ГБ
- Сетевые адаптеры: NAT и host-only

## Доступ по SSH

```bash
ssh devops
```

Ключ `~/.ssh/devops_vm`, парольная аутентификация отключена.

## Веб-сервер

```bash
sudo apt install -y nginx
sudo nginx -t
sudo systemctl reload nginx
```
