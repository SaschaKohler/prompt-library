import pytest
from django.test import TestCase
from django.contrib.auth.models import User
from prompts.models import Prompt
from .models import Comment


class CommentModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.prompt = Prompt.objects.create(title='Test Prompt', content='Content', author=self.user)

    def test_comment_creation(self):
        comment = Comment.objects.create(
            user=self.user,
            prompt=self.prompt,
            content='This is a test comment.'
        )
        self.assertEqual(comment.content, 'This is a test comment.')
        self.assertEqual(comment.user, self.user)
        self.assertEqual(comment.prompt, self.prompt)
        self.assertIsNone(comment.parent)

    def test_comment_str(self):
        comment = Comment.objects.create(user=self.user, prompt=self.prompt, content='Comment')
        self.assertEqual(str(comment), 'Comment by testuser on Test Prompt')

    def test_comment_with_parent(self):
        parent_comment = Comment.objects.create(user=self.user, prompt=self.prompt, content='Parent')
        reply = Comment.objects.create(
            user=self.user,
            prompt=self.prompt,
            content='Reply',
            parent=parent_comment
        )
        self.assertEqual(reply.parent, parent_comment)
        self.assertIn(reply, parent_comment.replies.all())
