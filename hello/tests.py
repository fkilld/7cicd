from django.test import TestCase, Client


class HelloWorldViewTest(TestCase):
    """Test cases for the Hello World view."""

    def setUp(self):
        """Set up test client."""
        self.client = Client()

    def test_hello_world_view(self):
        """Test that the hello world view returns correct response."""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Hello, World!')

