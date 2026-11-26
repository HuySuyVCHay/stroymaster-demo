import logging

import requests
from django.conf import settings

logger = logging.getLogger(__name__)


def notify_new_lead(lead):
    token = settings.TELEGRAM_BOT_TOKEN
    chat_id = settings.TELEGRAM_CHAT_ID
    if not token or not chat_id:
        return False
    service = lead.service.title if lead.service else "не указана"
    text = (
        "🔔 Новая заявка с сайта\n\n"
        f"👤 {lead.name}\n"
        f"📞 {lead.phone}\n"
        f"🛠 {service}\n"
        f"💬 {lead.message or '—'}"
    )
    try:
        response = requests.post(
            f"https://api.telegram.org/bot{token}/sendMessage",
            json={"chat_id": chat_id, "text": text},
            timeout=5,
        )
        return response.ok
    except requests.RequestException:
        logger.exception("Не удалось отправить заявку в Telegram")
        return False
