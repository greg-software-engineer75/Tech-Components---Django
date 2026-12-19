from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from ..models import Component

# Create your tests here.

class LoginTestCase(TestCase):

    def setUp(self):
        self.clientTest = User.objects.create_user(username = "testuser", password= " senha1234")
        self.componentTest = Component.objects.create(name = "Test Component", brand = "Test Brand", price = 100.00, user = self.clientTest)

    def test_login_to_continue_list(self):

        url_list_components = reverse("components:list_components")
        response_list = self.client.get(url_list_components)
        self.assertRedirects(response_list, "/login/?next=/products/list/")

    def test_login_to_continue_create(self):

        url_create_component = reverse("components:create_component")
        response_create = self.client.get(url_create_component)
        self.assertRedirects(response_create, "/login/?next=/products/create/")

    def test_login_to_continue_edit(self):
        url_edit_component = reverse("components:edit_component", args=[self.componentTest.id])
        response_edit = self.client.get(url_edit_component)
        url_destination = reverse("components:login") + "?next=" + url_edit_component
        self.assertRedirects(response_edit, url_destination)

    def test_login_to_continue_delete(self):
        url_delete_component = reverse("components:delete_component", args=[self.componentTest.id])
        response_delete = self.client.post(url_delete_component)
        url_destination = reverse("components:login") + "?next=" + url_delete_component
        self.assertRedirects(response_delete, url_destination)
        self.assertTrue(Component.objects.filter(id=self.componentTest.id).exists())