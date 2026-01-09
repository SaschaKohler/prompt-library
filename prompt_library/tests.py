import pytest
from django.test import TestCase, RequestFactory
from django.contrib.auth.models import User, AnonymousUser
from categories.models import Category
from prompts.models import Prompt, Rating
from .views import HomeView
from prompts.views import PromptListView


class HomeViewTest(TestCase):
    def setUp(self):
        self.factory = RequestFactory()
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.category = Category.objects.create(name='Test Category')
        self.prompt = Prompt.objects.create(
            title='Test Prompt',
            content='Content',
            author=self.user
        )
        self.prompt.categories.add(self.category)
        Rating.objects.create(user=self.user, prompt=self.prompt, score=5)

    def test_home_view_context(self):
        request = self.factory.get('/')
        view = HomeView()
        view.request = request
        context = view.get_context_data()
        self.assertIn('featured_prompts', context)
        featured = context['featured_prompts']
        self.assertGreater(len(featured), 0)


class PromptListViewTest(TestCase):
    def setUp(self):
        self.factory = RequestFactory()
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.category = Category.objects.create(name='Test Category')
        self.prompt1 = Prompt.objects.create(
            title='First Prompt',
            content='Content 1',
            author=self.user,
            tags='tag1'
        )
        self.prompt1.categories.add(self.category)
        self.prompt2 = Prompt.objects.create(
            title='Second Prompt',
            content='Content 2',
            author=self.user,
            tags='tag2'
        )

    def test_prompt_list_queryset(self):
        request = self.factory.get('/prompts/')
        view = PromptListView()
        view.request = request
        queryset = view.get_queryset()
        self.assertEqual(queryset.count(), 2)

    def test_prompt_list_search(self):
        request = self.factory.get('/prompts/', {'search': 'First'})
        view = PromptListView()
        view.request = request
        queryset = view.get_queryset()
        self.assertEqual(queryset.count(), 1)
        self.assertEqual(queryset[0].title, 'First Prompt')

    def test_prompt_list_category_filter(self):
        request = self.factory.get('/prompts/', {'category': 'Test Category'})
        view = PromptListView()
        view.request = request
        queryset = view.get_queryset()
        self.assertEqual(queryset.count(), 1)
        self.assertEqual(queryset[0].title, 'First Prompt')

    def test_prompt_list_context(self):
        request = self.factory.get('/prompts/')
        view = PromptListView()
        view.request = request
        view.kwargs = {}
        view.object_list = view.get_queryset()
        context = view.get_context_data()
        self.assertIn('search', context)
        self.assertIn('category_filter', context)
        self.assertEqual(context['search'], '')
        self.assertEqual(context['category_filter'], '')