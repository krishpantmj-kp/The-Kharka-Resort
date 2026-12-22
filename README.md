# The Kharka Resort — Premium Django Web Application & CMS

A production-minded, database-driven digital experience and Content Management System built for **The Kharka Resort**, located in Bhimdatta Municipality (Mahendranagar), Kanchanpur District, Sudurpashchim Province, Nepal.

---

## 🌟 Key Features

1. **Brand Aesthetic & Responsive UX**:
   - Nature-inspired hospitality palette (Forest Green `#14291D`, Warm Ivory, Earthy Sand Stone, and Gold accents `#D4A359`).
   - Mobile-first responsive navigation with drawer, touch targets, and accessibility.

2. **Full Dynamic CMS (Django Unfold)**:
   - Modern Tailwind-inspired administration panel via Django Unfold.
   - Resort business profile, contact details, operating hours, and location.
   - Room categories, amenities, gallery images, and rates.
   - Restaurant & Garden Cafe menu items with dietary and chef-special tags.
   - Special promotions, validity periods, and event packages.
   - Testimonials, gallery showcase, and FAQs.

3. **Critical Facility Status Management**:
   - Five explicit facility statuses: *Available*, *Under Construction*, *Planned*, *Temporarily Unavailable*, *Closed*.
   - Dedicated **"Coming Soon at The Kharka Resort"** section with verified construction progress notes and notification subscription.
   - Honest communication preventing false claims about uncompleted amenities (e.g. swimming pool & grand banquet hall).

4. **Inquiry & Booking Workflows**:
   - Multi-purpose inquiry system for accommodations, garden dining, celebration lawns, and upcoming facility alerts.
   - Anti-spam honeypot protection, date consistency validation, and admin status tracking (*New, Contacted, Quoted, Confirmed*).

5. **Progressive Web App (PWA)**:
   - Web App Manifest with responsive icons (72px to 512px).
   - Service Worker (`/sw.js`) with smart caching strategies and branded offline fallback (`/offline/`).
   - Mobile hamburger menu and desktop install triggers.

6. **Web Push Notifications (VAPID)**:
   - genuine Web Push API with ECDSA VAPID keys.
   - Admin broadcast action in Django Unfold to notify subscribed devices with deep-links and custom banners.

7. **Kharka Resort Assistant Widget**:
   - Lightweight, deterministic assistant matching customer queries against published CMS knowledge.
   - Provides honest answers regarding room rates, pool construction status, location, dining hours, and direct booking links.

8. **SEO & Security Best Practices**:
   - Structured JSON-LD schema markup, Open Graph tags, XML Sitemap (`/sitemap.xml`), `robots.txt`, and CSRF protection.

---

## 🚀 Local Development Setup

### 1. Activate the Virtual Environment
On Windows PowerShell:
```powershell
.\venv\Scripts\Activate.ps1
```
Or in Windows Command Prompt:
```cmd
venv\Scripts\activate.bat
```

*(Alternatively, run commands directly via `.\venv\Scripts\python.exe manage.py ...`)*

### 2. Environment Variables
Ensure `.env` exists in the root directory (a secure template is provided in `.env.example`):
```ini
SECRET_KEY=your_secret_key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1,*.ngrok-free.app
SITE_URL=http://localhost:8000
VAPID_PUBLIC_KEY=your_vapid_public_key
VAPID_PRIVATE_KEY="-----BEGIN PRIVATE KEY-----\n...\n-----END PRIVATE KEY-----"
VAPID_ADMIN_EMAIL=info@kharkaresort.com
```

### 3. Database & Superuser
SQLite is used automatically for local development. Run migrations and create the CMS admin account:
```powershell
.\venv\Scripts\python.exe manage.py migrate
.\venv\Scripts\python.exe manage.py createsuperuser
```
*A default development admin account has already been created:*
- **Username:** `admin`
- **Password:** `admin12345`

### 4. Running the Development Server
```powershell
.\venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```
- **Public Website:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- **Django Unfold CMS Admin:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## 🌐 Ngrok HTTPS Tunneling for PWA & Push Testing

To test Service Workers and Web Push on mobile devices with HTTPS:
1. Ensure your ngrok authtoken is configured:
   ```cmd
   ngrok config add-authtoken <YOUR_TOKEN>
   ```
2. Start the tunnel:
   ```cmd
   ngrok http 8000
   ```
3. Add the temporary ngrok domain to `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS` in `.env`.

---

## 🧪 Automated Testing
Run the comprehensive test suite covering core views, facility statuses, booking submissions, PWA assets, and assistant responses:
```powershell
.\venv\Scripts\python.exe manage.py test tests
```

---

## 📋 Information Checklist for Resort Owner Verification
- [ ] Confirmed primary phone numbers and WhatsApp business number.
- [ ] Final opening date for the upcoming Swimming Pool and Sun Deck.
- [ ] Final opening date for the Grand Banquet and Conference Hall.
- [ ] Exact room category rates and seasonal tariff adjustments.
- [ ] Official high-resolution photos of the resort property and dining dishes.
