# لونا شاپ | LUNA SHOP

پروژه آموزشی فروشگاه اکسسوری با Django، رابط فارسی راست‌چین، تم روشن و طراحی واکنش‌گرا.

## ساختار پروژه

```text
luna_shop/                 ← پوشه اصلی پروژه
├── manage.py
├── requirements.txt
├── luna_shop/             ← تنظیمات پروژه
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── core/                  ← تنها اپ پروژه
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── admin.py
    ├── apps.py
    ├── tests.py
    ├── migrations/
    ├── fixtures/
    │   └── demo_products.json
    ├── templates/
    │   ├── home.html
    │   ├── about.html
    │   ├── contact.html
    │   ├── dashboard.html
    │   ├── add_product.html
    │   ├── edit_product.html
    │   └── delete_product.html
    └── static/
        ├── css/style.css
        ├── js/main.js
        └── images/
```

هر HTML مستقل است؛ از base.html، extends یا include برای قالب‌ها استفاده نشده است. منو و فوتر در هر صفحه جداگانه نوشته شده‌اند. فایل CSS و JS مشترک است.

## نصب و اجرا

با Python 3.10 یا جدیدتر، پوشه‌ای را که manage.py در آن قرار دارد باز کنید و دستورات زیر را در ترمینال اجرا کنید:

```bash
python -m venv .venv
```

فعال‌سازی در ویندوز PowerShell: `.venv\Scripts\Activate.ps1`

فعال‌سازی در Linux/macOS: `source .venv/bin/activate`

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata demo_products
python manage.py runserver
```

آدرس سایت: http://127.0.0.1:8000/

دستور loaddata اختیاری است و پنج محصول نمونه وارد می‌کند. فقط در شروع کار اجرا شود؛ اجرای دوباره می‌تواند محصولات با شناسه‌های مشابه را بازنویسی کند. بدون آن از داشبورد محصول جدید اضافه کنید.

برای پنل مدیریت پیش‌فرض Django:

```bash
python manage.py createsuperuser
```

آدرس: http://127.0.0.1:8000/admin/

## مسیرها و وظیفه هر ویو

| آدرس | ویو | قالب |
|---|---|---|
| `/` | home | home.html |
| `/about/` | about | about.html |
| `/contact/` | contact | contact.html |
| `/dashboard/` | dashboard | dashboard.html |
| `/dashboard/add/` | add_product | add_product.html |
| `/dashboard/edit/1/` | edit_product | edit_product.html |
| `/dashboard/delete/1/` | delete_product | delete_product.html |

در مسیرهای ویرایش و حذف عدد 1 نمونه شناسه محصول است. GET صفحه را نمایش می‌دهد و POST تغییرات را اعمال می‌کند. حذف تنها پس از تأیید و ارسال فرم POST انجام می‌شود.

## مدل Product

فقط یک مدل اختصاصی داریم: name (نام)، category (دسته‌بندی متنی)، price (قیمت صحیح نامنفی به تومان)، quantity (تعداد صحیح نامنفی)، description (توصیف). Django شناسه id را به صورت خودکار می‌سازد. هیچ مدل دسته‌بندی یا تصویر جداگانه‌ای وجود ندارد. تصاویر نمونه بر اساس نام دسته‌بندی از static خوانده می‌شوند و برای دسته‌های دیگر تصویر عمومی نمایش داده می‌شود.

روند درخواست: کاربر ← urls.py ← views.py ← models.py و پایگاه داده ← templates ← پاسخ HTML.

فرم‌ها با HTML معمولی، request.POST و full_clean برای اعتبارسنجی نوشته شده‌اند؛ از ModelForm یا کلاس‌ویو استفاده نشده است. صفحات تماس و درباره ما ثابت هستند. جستجو و منوی موبایل با JavaScript انجام می‌شوند.

## اجرای پروژه در GitHub Codespaces

محتویات پوشه اصلی (شامل manage.py و پوشه مخفی .devcontainer) را در ریشه ریپوزیتوری قرار دهید. از Code → Codespaces → Create codespace استفاده کنید. تنظیمات devcontainer نصب و migrate و داده نمونه را انجام می‌دهد. سپس در ترمینال:

```bash
python manage.py runserver 0.0.0.0:8000
```

از تب Ports پورت 8000 را باز کنید. پورت را Private نگه دارید. برای نسخه مستقل هر دانش‌آموز می‌توان از Template repository و Use this template استفاده کرد.

## تست و محدودیت‌ها

```bash
python manage.py check
python manage.py test
```

تست‌های CRUD و نمایش صفحات در tests.py نوشته شده‌اند. بررسی نحو پایتون و جاوااسکریپت انجام شده است؛ اجرای تست‌های Django در محیط ساخت به دلیل نصب نبودن Django ممکن نبوده است.

این پروژه برای آموزش محلی است. داشبورد ورود اجباری ندارد؛ در انتشار عمومی باید احراز هویت، کنترل دسترسی مدیر و تنظیمات امن اضافه شود. اطلاعات تماس نمونه است و باید جایگزین شود. سبد خرید، پرداخت، ثبت سفارش و آپلود تصویر عمداً در این نسخه وجود ندارند.
