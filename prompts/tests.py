import pytest
from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from django.core.exceptions import ValidationError
from categories.models import Category
from .models import Prompt, Rating, Favorite
from .forms import PromptForm, RatingForm, FavoriteForm
from .views import PromptListView, PromptDetailView, PromptCreateView, rate_prompt, toggle_favorite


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

    def test_prompt_with_description_and_tags(self):
        prompt = Prompt.objects.create(
            title='Test Prompt',
            description='A description',
            content='Content',
            tags='tag1,tag2',
            author=self.user
        )
        self.assertEqual(prompt.description, 'A description')
        self.assertEqual(prompt.tags, 'tag1,tag2')

    def test_prompt_blank_fields(self):
        prompt = Prompt.objects.create(
            title='Test Prompt',
            content='Content',
            author=self.user
        )
        self.assertEqual(prompt.description, '')
        self.assertEqual(prompt.tags, '')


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

    def test_rating_score_choices(self):
        # Valid scores - create different prompts for each
        for score in range(1, 6):
            prompt = Prompt.objects.create(title=f'Prompt {score}', content='Content', author=self.user)
            rating = Rating.objects.create(user=self.user, prompt=prompt, score=score)
            self.assertEqual(rating.score, score)
        # Invalid score should raise ValidationError
        with self.assertRaises(ValidationError):
            rating = Rating(user=self.user, prompt=self.prompt, score=6)
            rating.full_clean()


class FavoriteModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.prompt = Prompt.objects.create(title='Test Prompt', content='Content', author=self.user)

    def test_favorite_creation(self):
        favorite = Favorite.objects.create(user=self.user, prompt=self.prompt)
        self.assertEqual(favorite.user, self.user)
        self.assertEqual(favorite.prompt, self.prompt)

    def test_favorite_str(self):
        favorite = Favorite.objects.create(user=self.user, prompt=self.prompt)
        self.assertEqual(str(favorite), 'testuser favorited Test Prompt')

    def test_unique_favorite_per_user_prompt(self):
        Favorite.objects.create(user=self.user, prompt=self.prompt)
        with self.assertRaises(Exception):  # IntegrityError
            Favorite.objects.create(user=self.user, prompt=self.prompt)


class PromptFormTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.category = Category.objects.create(name='Test Category')

    def test_prompt_form_valid(self):
        data = {
            'title': 'Test Prompt',
            'description': 'Description',
            'content': 'Content',
            'tags': 'tag1, tag2'
        }
        form = PromptForm(data=data)
        form.fields['categories'].queryset = Category.objects.all()
        self.assertTrue(form.is_valid())
        prompt = form.save(commit=False)
        prompt.author = self.user
        prompt.save()
        form.save_m2m()
        self.assertEqual(prompt.title, 'Test Prompt')
        self.assertEqual(prompt.tags, 'tag1,tag2')

    def test_prompt_form_invalid_missing_title(self):
        data = {
            'description': 'Description',
            'content': 'Content',
        }
        form = PromptForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('title', form.errors)

    def test_prompt_form_clean_tags(self):
        data = {
            'title': 'Test',
            'content': 'Content',
            'tags': '  tag1 , tag2  , '
        }
        form = PromptForm(data=data)
        form.fields['categories'].queryset = Category.objects.all()
        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data['tags'], 'tag1,tag2')


class RatingFormTest(TestCase):
    def test_rating_form_valid(self):
        data = {'score': 5}
        form = RatingForm(data=data)
        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data['score'], 5)

    def test_rating_form_invalid_score(self):
        data = {'score': 6}
        form = RatingForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('score', form.errors)


class FavoriteFormTest(TestCase):
    def test_favorite_form_valid(self):
        # FavoriteForm has no fields, so it's always valid when bound
        form = FavoriteForm(data={})
        self.assertTrue(form.is_valid())


class PromptListViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.category = Category.objects.create(name='Test Category')
        self.prompt1 = Prompt.objects.create(title='Prompt 1', content='Content 1', author=self.user)
        self.prompt1.categories.add(self.category)
        self.prompt2 = Prompt.objects.create(title='Prompt 2', content='Content 2', author=self.user, tags='tag1')

    def test_prompt_list_view_get(self):
        response = self.client.get(reverse('prompt_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'prompts/prompt_list.html')
        self.assertIn('prompts', response.context)
        self.assertEqual(len(response.context['prompts']), 2)

    def test_prompt_list_view_search(self):
        response = self.client.get(reverse('prompt_list'), {'search': 'Prompt 1'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['prompts']), 1)
        self.assertEqual(response.context['prompts'][0], self.prompt1)

    def test_prompt_list_view_category_filter(self):
        response = self.client.get(reverse('prompt_list'), {'category': 'Test Category'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['prompts']), 1)
        self.assertEqual(response.context['prompts'][0], self.prompt1)

    def test_prompt_list_view_sort_created_at(self):
        response = self.client.get(reverse('prompt_list'), {'sort': 'created_at'})
        self.assertEqual(response.status_code, 200)
        prompts = list(response.context['prompts'])
        self.assertEqual(prompts[0], self.prompt2)  # Assuming prompt2 created later

    def test_prompt_list_view_authenticated_favorites(self):
        self.client.login(username='testuser', password='12345')
        Favorite.objects.create(user=self.user, prompt=self.prompt1)
        response = self.client.get(reverse('prompt_list'))
        self.assertEqual(response.status_code, 200)
        # Check if is_favorited is in context
        for prompt in response.context['prompts']:
            if prompt == self.prompt1:
                self.assertTrue(hasattr(prompt, 'is_favorited'))


class PromptDetailViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.prompt = Prompt.objects.create(title='Test Prompt', content='Content', author=self.user)

    def test_prompt_detail_view_get(self):
        response = self.client.get(reverse('prompt_detail', args=[self.prompt.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'prompts/prompt_detail.html')
        self.assertEqual(response.context['prompt'], self.prompt)
        self.assertEqual(response.context['avg_rating'], 0)
        self.assertEqual(response.context['rating_count'], 0)

    def test_prompt_detail_view_with_ratings(self):
        Rating.objects.create(user=self.user, prompt=self.prompt, score=5)
        response = self.client.get(reverse('prompt_detail', args=[self.prompt.pk]))
        self.assertEqual(response.context['avg_rating'], 5.0)
        self.assertEqual(response.context['rating_count'], 1)

    def test_prompt_detail_view_authenticated(self):
        self.client.login(username='testuser', password='12345')
        Rating.objects.create(user=self.user, prompt=self.prompt, score=4)
        Favorite.objects.create(user=self.user, prompt=self.prompt)
        response = self.client.get(reverse('prompt_detail', args=[self.prompt.pk]))
        self.assertEqual(response.context['user_rating'].score, 4)
        self.assertTrue(response.context['is_favorited'])


class PromptCreateViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.category = Category.objects.create(name='Test Category')

    def test_prompt_create_view_get_authenticated(self):
        self.client.login(username='testuser', password='12345')
        response = self.client.get(reverse('prompt_create'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'prompts/prompt_form.html')

    def test_prompt_create_view_get_unauthenticated(self):
        response = self.client.get(reverse('prompt_create'))
        self.assertEqual(response.status_code, 302)  # Redirect to login

    def test_prompt_create_view_post_valid(self):
        self.client.login(username='testuser', password='12345')
        data = {
            'title': 'New Prompt',
            'content': 'New Content',
            'categories': [self.category.pk],
            'tags': 'tag1, tag2'
        }
        response = self.client.post(reverse('prompt_create'), data)
        self.assertEqual(response.status_code, 302)  # Redirect to list
        self.assertTrue(Prompt.objects.filter(title='New Prompt').exists())
        prompt = Prompt.objects.get(title='New Prompt')
        self.assertEqual(prompt.author, self.user)
        self.assertIn(self.category, prompt.categories.all())

    def test_prompt_create_view_post_invalid(self):
        self.client.login(username='testuser', password='12345')
        data = {'content': 'Content'}  # Missing title
        response = self.client.post(reverse('prompt_create'), data)
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Prompt.objects.filter(content='Content').exists())


class RatePromptViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.prompt = Prompt.objects.create(title='Test Prompt', content='Content', author=self.user)

    def test_rate_prompt_post_authenticated(self):
        self.client.login(username='testuser', password='12345')
        data = {'score': 5}
        response = self.client.post(reverse('rate_prompt', args=[self.prompt.pk]), data)
        self.assertEqual(response.status_code, 200)
        self.assertIn('5.0', response.content.decode())
        self.assertTrue(Rating.objects.filter(user=self.user, prompt=self.prompt, score=5).exists())

    def test_rate_prompt_update_rating(self):
        self.client.login(username='testuser', password='12345')
        Rating.objects.create(user=self.user, prompt=self.prompt, score=3)
        data = {'score': 4}
        response = self.client.post(reverse('rate_prompt', args=[self.prompt.pk]), data)
        self.assertEqual(response.status_code, 200)
        rating = Rating.objects.get(user=self.user, prompt=self.prompt)
        self.assertEqual(rating.score, 4)

    def test_rate_prompt_invalid_form(self):
        self.client.login(username='testuser', password='12345')
        data = {'score': 6}  # Invalid
        response = self.client.post(reverse('rate_prompt', args=[self.prompt.pk]), data)
        self.assertEqual(response.status_code, 200)
        # Should not create rating
        self.assertFalse(Rating.objects.filter(user=self.user, prompt=self.prompt).exists())


class ToggleFavoriteViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.prompt = Prompt.objects.create(title='Test Prompt', content='Content', author=self.user)

    def test_toggle_favorite_add(self):
        self.client.login(username='testuser', password='12345')
        response = self.client.post(reverse('toggle_favorite', args=[self.prompt.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertIn('text-red-600', response.content.decode())
        self.assertTrue(Favorite.objects.filter(user=self.user, prompt=self.prompt).exists())

    def test_toggle_favorite_remove(self):
        self.client.login(username='testuser', password='12345')
        Favorite.objects.create(user=self.user, prompt=self.prompt)
        response = self.client.post(reverse('toggle_favorite', args=[self.prompt.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertIn('text-gray-400', response.content.decode())
        self.assertFalse(Favorite.objects.filter(user=self.user, prompt=self.prompt).exists())
