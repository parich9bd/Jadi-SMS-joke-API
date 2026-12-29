# Jadi SMS Joke API

یک اسکریپت سادهٔ پایتون که یک جوک انگلیسی از [icanhazdadjoke](https://icanhazdadjoke.com/) دریافت می‌کند و آن را با سرویس پیامکی [کاوه‌نگار](https://kavenegar.com/) به شمارهٔ دلخواه می‌فرستد.

![مسیر دریافت جوک و ارسال پیامک](assets/flow.svg)

## نحوهٔ کار

1. اسکریپت از API سرویس icanhazdadjoke یک جوک می‌گیرد.
2. متن جوک را از پاسخ استخراج می‌کند.
3. با استفاده از API کاوه‌نگار، آن را به شمارهٔ گیرنده ارسال می‌کند.

این پروژه یک **اسکریپت خط فرمان** است؛ خودش API یا زمان‌بند اجرا نمی‌کند.

## پیش‌نیازها

- Python 3 و pip
- دسترسی اینترنت به سرویس جوک و کاوه‌نگار
- حساب کاوه‌نگار، کلید API، خط ارسال معتبر و اعتبار کافی برای ارسال پیامک

## نصب و اجرا

```bash
git clone https://github.com/parich9bd/Jadi-SMS-joke-API.git
cd Jadi-SMS-joke-API
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests kavenegar
```

در Windows به‌جای دستور فعال‌سازی بالا، در PowerShell اجرا کنید:

```powershell
.venv\Scripts\Activate.ps1
```

اطلاعات کاوه‌نگار و شمارهٔ گیرنده را در متغیرهای محیطی قرار دهید. نمونه برای macOS و Linux:

```bash
export KAVENEGAR_API_KEY='your-api-key'
export KAVENEGAR_SENDER='your-sender-number'
export SMS_RECEPTOR='09xxxxxxxxx'
python Joke-Api/send_joke_sms.py
```

در PowerShell:

```powershell
$env:KAVENEGAR_API_KEY = 'your-api-key'
$env:KAVENEGAR_SENDER = 'your-sender-number'
$env:SMS_RECEPTOR = '09xxxxxxxxx'
python Joke-Api/send_joke_sms.py
```

هر بار اجرای موفق اسکریپت یک درخواست ارسال پیامک ثبت می‌کند و ممکن است هزینه داشته باشد. چاپ پیام موفقیت به معنی پذیرش درخواست است، نه لزوماً تحویل پیامک به گوشی.

## ساختار پروژه

```text
.
├── assets/
│   └── flow.svg                 # نمودار مسیر ارسال
├── Joke-Api/
│   └── send_joke_sms.py         # دریافت جوک و ارسال پیامک
└── README.md
```

## مدیریت خطا

برنامه پیش از دریافت جوک، تنظیم بودن متغیرهای محیطی را بررسی می‌کند. در صورت مشکل شبکه، پاسخ نامعتبر سرویس جوک یا خطای کاوه‌نگار، پیام راهنما نشان می‌دهد و با کد خروجی غیرصفر متوقف می‌شود.

در صورت قطع ارتباط هنگام ارسال، پیش از تلاش مجدد وضعیت پیامک را در پنل کاوه‌نگار بررسی کنید؛ ممکن است درخواست قبلی ثبت شده باشد.

کلید API را در کد، README یا مخزن گیت قرار ندهید.
