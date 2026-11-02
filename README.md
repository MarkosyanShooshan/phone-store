# 📱 Phone Store (Django Web Application)

[ 🇬🇧 English Version ](#english) | [ 🇦🇲 Հայերեն Տարբերակ ](#armenian)

---

<span id="english"></span>
## 🇬🇧 English

> A modern e-commerce web application built with Python and the Django framework, designed as an interactive smartphone catalog and electronics storefront.

### 📌 About the Project

The **Phone Store** platform enables users to browse a dynamic catalog of smartphones and mobile accessories. Customers can view detailed technical specifications (processors, camera setups, battery capacity, storage options), filter products by manufacturer/brand, and explore device galleries.

The project demonstrates solid Django fundamentals, including relational data modeling (Brands, Categories, and Products), slug-based SEO-friendly routing, dynamic search/filter features, and a fully configured Django Admin panel for catalog and stock management.

### ✨ Key Features

- **Device Catalog & Brand Filtering:** Browse smartphones grouped by popular brands (Apple, Samsung, Xiaomi, etc.) and categories.
- **Detailed Technical Specifications:** Comprehensive device pages showcasing RAM, internal storage, color variants, pricing, and high-resolution product imagery.
- **SEO-Friendly URLs:** Dynamic and clean routing generated automatically from device names via slugs (e.g., `/phones/iphone-15-pro`).
- **Robust Django Admin Panel:** Streamlined backend interface for managing device inventory, adding new models, adjusting prices, and managing stock levels.
- **Media Asset Pipeline:** Automated upload and handling of product cover photos and galleries using Django Media pipeline and Pillow.
- **Modular Frontend Architecture:** Built on the Django Template Language (DTL) with template inheritance and responsive styling.

### 🛠 Tech Stack

- **Backend:** Python 3.x, Django
- **Database:** SQLite3 (Django ORM)
- **Frontend:** HTML5, CSS3, Django Templates
- **Image Processing:** Pillow

### 📂 Project Structure

```text
phone_store/
│
├── store/                  # Main store application (Models, Views, URLs)
│   ├── models.py           # Schemas (Phone, Brand, Category, etc.)
│   ├── views.py            # Catalog logic and detail views
│   ├── urls.py             # Route routing rules
│   └── admin.py            # Admin configuration
│
├── templates/              # HTML templates (base.html, product lists, details)
├── static/                 # Static assets (CSS styling, icons)
├── manage.py               # Django management script
├── requirements.txt        # Project dependencies
└── .gitignore              # Git ignored files
```

🚀 Installation & Setup

Clone the repository:

git clone https://github.com/MarkosyanShooshan/phone-store.git
cd phone-store

Create and activate a virtual environment:
Windows:
python -m venv venv
venv\Scripts\activate

macOS / Linux:
python3 -m venv venv
source venv/bin/activate

Install dependencies:
pip install -r requirements.txt

Apply database migrations:
python manage.py migrate

Create an admin superuser:
python manage.py createsuperuser

Run the development server:
python manage.py runserver

Open http://127.0.0.1:8000/ in your browser.



<span id="armenian"></span>
🇦🇲 Հայերեն


Ժամանակակից և հարմարավետ վեբ-հավելված՝ ստեղծված Python-ով և Django ֆրեյմվորքով։ Նախագիծն իրենից ներկայացնում է սմարթֆոնների և տեխնիկայի առցանց կատալոգ (խանութ)։

📌 Նախագծի մասին

Phone Store նախագիծը նպատակ ունի ապահովել սմարթֆոնների արագ որոնում և ընտրություն։ Հավելվածը թույլ է տալիս զննել հեռախոսների տեսականին ըստ բրենդների, ծանոթանալ մանրամասն տեխնիկական պարամետրերին (օպերատիվ հիշողություն, պրոցեսոր, մարտկոց, տեսախցիկ), ինչպես նաև տեսնել լուսանկարներն ու գները։
Նախագիծը ցուցադրում է Django-ի կարևորագույն հնարավորությունները՝ տվյալների բազայի ռելյացիոն մոդելներ (Brands, Phones), slug-երի վրա հիմնված գեղեցիկ հասցեներ (SEO-friendly), նկարների մշակում (Pillow) և Django Admin վահանակ՝ ապրանքների տեսականին արագ խմբագրելու համար։

✨ Հիմնական հնարավորությունները

Ապրանքների Կատալոգ և Ֆիլտրացիա — Հեռախոսների տեսականու դիտում ըստ բրենդների (Apple, Samsung, Xiaomi և այլն)։
Տեխնիկական Բնութագրեր (Product Details) — Մանրամասն էջեր՝ գների, պարամետրերի, գույների և լուսանկարների ցուցադրմամբ։
SEO-Friendly URLs — Հեռախոսների անունների հիման վրա ավտոմատ ստեղծվող հասցեներ (slugs):
Հզոր Django Admin Վահանակ — Խանութի տեսականու, բրենդների, գների և առկայության ամբողջական կառավարում։
Մեդիա Նկարների Կառավարում — Հեռախոսների բարձրորակ լուսանկարների ներբեռնում և ցուցադրում։
Մոդուլային Շաբլոններ — Կոկիկ դիզայն՝ Django Template Language-ի շաբլոնների ժառանգմամբ։

👤 Հեղինակ (Author)
- **Shooshan Markosyan** — [GitHub Profile](https://github.com/MarkosyanShooshan)