from django.contrib.staticfiles import finders
from django.test import TestCase
from django.urls import reverse

from storefront.models import ContactMessage


class StorefrontPageTests(TestCase):
    def test_main_pages_render(self):
        for page in ("home", "store", "about", "contact", "login"):
            with self.subTest(page=page):
                response = self.client.get(reverse(page))
                self.assertEqual(response.status_code, 200)

    def test_homepage_navigation_and_static_asset_links_render(self):
        response = self.client.get(reverse("home"))

        for path in ("/", "/store/", "/about/", "/contact/", "/login/"):
            with self.subTest(path=path):
                self.assertContains(response, f'href="{path}"')
        self.assertContains(response, 'href="/static/css/style.css"')
        self.assertContains(response, 'src="/static/js/site.js"')
        for asset in (
            "css/style.css",
            "js/site.js",
            "images/hero-still-life.svg",
            "images/our-story.svg",
            "images/everyday-tote.svg",
            "images/ceramic-pour-over.svg",
            "images/weekend-knit.svg",
            "images/desk-companion.svg",
            "images/market-basket.svg",
            "images/soft-cotton-tee.svg",
        ):
            with self.subTest(asset=asset):
                self.assertIsNotNone(finders.find(asset))

    def test_contact_form_saves_a_message(self):
        response = self.client.post(
            reverse("contact"),
            {
                "name": "Taylor Example",
                "email": "taylor@example.com",
                "subject": "Order question",
                "message": "Could you help me with an order?",
            },
        )

        self.assertRedirects(response, reverse("contact"))
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_contact_form_rejects_invalid_email(self):
        response = self.client.post(
            reverse("contact"),
            {
                "name": "Taylor Example",
                "email": "not-an-email",
                "subject": "Order question",
                "message": "Could you help me with an order?",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 0)
