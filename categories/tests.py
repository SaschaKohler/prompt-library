import pytest
from django.test import TestCase
from .models import Category


class CategoryModelTest(TestCase):
    def test_category_creation(self):
        category = Category.objects.create(name="Test Category", description="A test category")
        self.assertEqual(category.name, "Test Category")
        self.assertEqual(category.description, "A test category")
        self.assertIsNone(category.parent)

    def test_category_str(self):
        category = Category.objects.create(name="Test Category")
        self.assertEqual(str(category), "Test Category")

    def test_category_with_parent(self):
        parent = Category.objects.create(name="Parent Category")
        child = Category.objects.create(name="Child Category", parent=parent)
        self.assertEqual(child.parent, parent)
        self.assertIn(child, parent.subcategories.all())

    def test_category_unique_name(self):
        Category.objects.create(name="Unique Category")
        with self.assertRaises(Exception):  # IntegrityError
            Category.objects.create(name="Unique Category")
