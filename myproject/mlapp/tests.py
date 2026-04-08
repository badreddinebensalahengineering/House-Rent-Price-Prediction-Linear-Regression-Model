from django.test import TestCase
from django.urls import reverse


class HomeViewTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Prediction du loyer")

    def test_prediction_is_displayed_for_valid_input(self):
        response = self.client.post(
            reverse("home"),
            {
                "bhk": "2",
                "size": "1200",
                "bathroom": "2",
                "rent": "15000",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertIsNotNone(response.context["prediction"])

    def test_invalid_input_shows_error(self):
        response = self.client.post(
            reverse("home"),
            {
                "bhk": "abc",
                "size": "1200",
                "bathroom": "2",
                "rent": "15000",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Veuillez saisir des valeurs numeriques valides")
