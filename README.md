# 📱 Phone Store (Django E-Commerce Catalog)

[🇬🇧 English Version](#english) | [🇦🇲 Հայերեն Տարբերակ](#armenian)

---

<span id="english"></span>

## 🇬🇧 English

> A modern, responsive e-commerce web application built with Python and the Django framework for an online smartphone store. It demonstrates clean catalog architecture, brand-based product filtering, detailed technical specification pages, and interactive storefront navigation.

### 📌 About the Project

**Phone Store** is a full-stack web application designed to simulate an electronics e-commerce storefront. Users can browse flagship smartphones, filter devices dynamically by brand/manufacturer, inspect detailed hardware specifications (RAM, Storage, Camera, Battery), and view high-resolution product images managed through Django's media system.

### ✨ Key Features

* **Brand & Category Filtering:** Interactive navigation allowing users to filter smartphones by brand (e.g., Apple, Samsung, Xiaomi) using slugified URLs.
* **Product Detail Views:** Dedicated specification pages for each smartphone featuring price, release year, technical specs, and stock status.
* **Featured / Best-Seller Highlights:** Curated showcase of top smartphones on the storefront homepage.
* **Media Image Handling:** Smooth upload and dynamic display of device thumbnails and banners powered by `Pillow` and Django Media storage.
* **Django Admin Integration:** Full administrative back-office for adding new brands, updating device specs, and managing inventory.
* **Responsive Storefront UI:** Clean, modern layout styled with custom CSS and modular Django Templates (`base.html`).

### 🛠 Tech Stack

* **Backend:** Python 3.x, Django
* **Database:** SQLite3 (Django ORM)
* **Frontend:** HTML5, CSS3, Django Templates (DTL)
* **Media Handling:** Pillow

### 📂 Project Structure

```text
phone-store/
│
├── store/                  # Core storefront application (Models, Views, URLs)
│   ├── models.py           # Brand and Phone schemas with technical specs
│   ├── views.py            # Storefront, filtering, and detail views
│   ├── urls.py             # Application routing
│   ├── admin.py            # Admin panel configuration
│   └── templates/          # App-specific HTML templates
│
├── phone_store/            # Project settings and root URL configuration
├── templates/              # Base layout templates
├── static/                 # Static assets (CSS styles, icons)
├── uploads/                # Uploaded device images
├── manage.py               # Django management script
├── requirements.txt        # Project dependencies
└── .gitignore              # Git ignored files
```

### 🚀 Installation & Setup

1. **Clone the repository:**

```bash
git clone https://github.com/MarkosyanShooshan/phone-store.git
cd phone-store
```

2. **Create and activate a virtual environment:**

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies:**

```bash
pip install -r requirements.txt
```

4. **Apply database migrations:**

```bash
python manage.py migrate
```

5. **Create a superuser (for Admin access):**

```bash
python manage.py createsuperuser
```

6. **Run the development server:**

```bash
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

---

<span id="armenian"></span>

## 🇦🇲 Հայերեն

> Ժամանակակից և պատասխանատու դիզայնով սմարթֆոնների առցանց խանութի վեբ-հավելված՝ ստեղծված Python-ով և Django ֆրեյմվորքով։ Նախագիծը ներկայացնում է կատալոգի կառուցվածք, ըստ բրենդի ֆիլտրում, տեխնիկական բնութագրերի դետալային էջեր և ապրանքների կառավարում։

### 📌 Նախագծի մասին

**Phone Store** հավելվածը հնարավորություն է տալիս օգտատերերին ուսումնասիրել սմարթֆոնների տեսականին, ֆիլտրել մոդելները ըստ արտադրողի (Apple, Samsung, Xiaomi և այլն) և դիտել յուրաքանչյուր սարքի տեխնիկական մանրամասները (հիշողություն, տեսախցիկ, մարտկոց, գին)։

### ✨ Հիմնական հնարավորությունները

* **Ֆիլտրում ըստ բրենդի** — Ապրանքների արագ խմբավորում ըստ արտադրողների՝ դինամիկ slug URL-ների միջոցով։
* **Դետալային էջեր** — Յուրաքանչյուր հեռախոսի ամբողջական բնութագիրը, նկարը և պահեստի առկայությունը։
* **Գլխավոր էջի լավագույն առաջարկներ** — Առանձնացված սմարթֆոնների ցուցադրություն գլխավոր էջում։
* **Նկարների մշակում** — Սմարթֆոնների նկարների վերբեռնում և ցուցադրում `Pillow` գրադարանով։
* **Django Admin վահանակ** — Նոր բրենդների և սմարթֆոնների հեշտ ավելացում և խմբագրում։

### 🚀 Տեղադրում և գործարկում

1. **Կլոնավորեք պահոցը (repository).**

```bash
git clone https://github.com/MarkosyanShooshan/phone-store.git
cd phone-store
```

2. **Ստեղծեք և ակտիվացրեք վիրտուալ միջավայրը.**

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Տեղադրեք անհրաժեշտ գրադարանները.**

```bash
pip install -r requirements.txt
```

4. **Կիրառեք բազայի միգրացիաները և գործարկեք սերվերը.**

```bash
python manage.py migrate
python manage.py runserver
```

Բացեք բրաուզերում՝ [http://127.0.0.1:8000/](http://127.0.0.1:8000/)։

---

* **Shooshan Markosyan** — [GitHub Profile](https://github.com/MarkosyanShooshan)