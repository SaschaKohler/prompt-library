import pytest
from django.test import TestCase
from django.contrib.auth.models import User
from categories.models import Category
from .models import Prompt, Rating


class PromptModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.category = Category.objects.create(name='Test Category')

    def test_prompt_creation(self):
        prompt = Prompt.objects.create(
            title='Test Prompt',
            content='This is a test prompt.',
            author=self.user
        )
        prompt.categories.add(self.category)
        self.assertEqual(prompt.title, 'Test Prompt')
        self.assertEqual(prompt.author, self.user)
        self.assertIn(self.category, prompt.categories.all())

    def test_prompt_str(self):
        prompt = Prompt.objects.create(title='Test Prompt', content='Content', author=self.user)
        self.assertEqual(str(prompt), 'Test Prompt')


class RatingModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.prompt = Prompt.objects.create(title='Test Prompt', content='Content', author=self.user)

    def test_rating_creation(self):
        rating = Rating.objects.create(user=self.user, prompt=self.prompt, score=5)
        self.assertEqual(rating.score, 5)
        self.assertEqual(rating.user, self.user)
        self.assertEqual(rating.prompt, self.prompt)

    def test_rating_str(self):
        rating = Rating.objects.create(user=self.user, prompt=self.prompt, score=4)
        self.assertEqual(str(rating), 'testuser rated Test Prompt 4')

    def test_unique_rating_per_user_prompt(self):
        Rating.objects.create(user=self.user, prompt=self.prompt, score=3)
        with self.assertRaises(Exception):  # IntegrityError
            Rating.objects.create(user=self.user, prompt=self.prompt, score=4)
