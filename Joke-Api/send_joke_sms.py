import os
import sys

import requests
from kavenegar import APIException, HTTPException, KavenegarAPI


REQUIRED_SETTINGS = ("KAVENEGAR_API_KEY", "KAVENEGAR_SENDER", "SMS_RECEPTOR")


def main():
    settings = {name: os.environ.get(name, "").strip() for name in REQUIRED_SETTINGS}
    missing = [name for name, value in settings.items() if not value]
    if missing:
        print(f"خطا: متغیرهای محیطی زیر تنظیم نشده‌اند: {', '.join(missing)}", file=sys.stderr)
        print("دستورهای بخش نصب و اجرای README را دنبال کنید.", file=sys.stderr)
        return 1

    try:
        response = requests.get("https://icanhazdadjoke.com/slack", timeout=10)
        response.raise_for_status()
    except requests.RequestException:
        print("خطا در دریافت جوک: اتصال اینترنت و دسترسی به سرویس جوک را بررسی کنید.", file=sys.stderr)
        return 1

    try:
        joke = response.json()["attachments"][0]["text"]
        if not isinstance(joke, str) or not joke.strip():
            raise ValueError("Empty or invalid joke")
    except (ValueError, KeyError, IndexError, TypeError):
        print("خطا: پاسخ سرویس جوک نامعتبر است؛ بعداً دوباره تلاش کنید.", file=sys.stderr)
        return 1

    try:
        api = KavenegarAPI(settings["KAVENEGAR_API_KEY"])
        api.sms_send({
            "sender": settings["KAVENEGAR_SENDER"],
            "receptor": settings["SMS_RECEPTOR"],
            "message": joke,
        })
    except APIException:
        print("خطای کاوه‌نگار: کلید API، شماره‌ها، اعتبار و وضعیت حساب را بررسی کنید.", file=sys.stderr)
        return 1
    except (HTTPException, requests.RequestException):
        print("خطای ارتباط با کاوه‌نگار: وضعیت درخواست را در پنل بررسی کنید، سپس در صورت نیاز دوباره تلاش کنید.", file=sys.stderr)
        return 1

    print("درخواست ارسال پیامک با موفقیت ثبت شد.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
