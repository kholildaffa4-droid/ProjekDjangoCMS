import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from django.contrib.auth import get_user_model
from django.contrib.sites.models import Site
from cms.api import create_page, publish_page
from cms.models import Page

# 1. Setup Site
site = Site.objects.get(id=1)
site.domain = '127.0.0.1:8000'
site.name = 'Universitas Nusantara'
site.save()
print("Site configured: Universitas Nusantara (127.0.0.1:8000)")

# 2. Setup Superuser
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    admin_user = User.objects.create_superuser('admin', 'admin@kampus.ac.id', 'admin123')
    print("Superuser created: username='admin', password='admin123'")
else:
    admin_user = User.objects.get(username='admin')
    print("Superuser 'admin' already exists.")

# 3. Setup CMS Initial Pages if not exist
if not Page.objects.filter(is_page_type=False).exists():
    print("Creating initial CMS pages...")
    # Home Page
    home_page = create_page(
        title="Beranda",
        template="home.html",
        language="id",
        slug="beranda",
        in_navigation=True,
        published=True
    )
    home_page.set_as_homepage()
    publish_page(home_page, user=admin_user, language="id")

    # Tentang Kami
    about_page = create_page(
        title="Tentang Kami",
        template="page.html",
        language="id",
        slug="tentang-kami",
        in_navigation=True,
        published=True
    )
    publish_page(about_page, user=admin_user, language="id")

    # Program Studi
    prodi_page = create_page(
        title="Program Studi",
        template="fullwidth.html",
        language="id",
        slug="program-studi",
        in_navigation=True,
        published=True
    )
    publish_page(prodi_page, user=admin_user, language="id")

    # Kontak
    contact_page = create_page(
        title="Kontak & Lokasi",
        template="page.html",
        language="id",
        slug="kontak",
        in_navigation=True,
        published=True
    )
    publish_page(contact_page, user=admin_user, language="id")

    print("Initial CMS pages created and published successfully!")
else:
    # Ensure home page is set
    home = Page.objects.filter(is_page_type=False).first()
    if home and not home.is_home:
        home.set_as_homepage()
        publish_page(home, user=admin_user, language="id")
    print("CMS pages ready.")
