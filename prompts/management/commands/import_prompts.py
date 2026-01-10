import json
import os
from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth.models import User
from prompts.models import Prompt
from categories.models import Category


class Command(BaseCommand):
    help = 'Import prompts from a JSON file'

    def add_arguments(self, parser):
        parser.add_argument('json_file', type=str, help='Path to the JSON file containing prompts')
        parser.add_argument('--author', type=str, default='admin', help='Username of the author for the prompts')
        parser.add_argument('--language', type=str, default='en', choices=['en', 'de'], help='Language of the prompts (en or de)')
        parser.add_argument(
            '--update-existing',
            action='store_true',
            help='Update existing prompts (matched by title) with values from the JSON file'
        )

    def handle(self, *args, **options):
        json_file = options['json_file']
        author_username = options['author']
        language = options['language']
        update_existing = options['update_existing']

        if not os.path.exists(json_file):
            raise CommandError(f'File "{json_file}" does not exist')

        try:
            with open(json_file, 'r') as f:
                data = json.load(f)
        except json.JSONDecodeError as e:
            raise CommandError(f'Invalid JSON file: {e}')

        try:
            author = User.objects.get(username=author_username)
        except User.DoesNotExist:
            raise CommandError(f'User "{author_username}" does not exist')

        for category_name, prompts in data.items():
            category, created = Category.objects.get_or_create(name=category_name)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created category: {category_name}'))
            else:
                self.stdout.write(f'Using existing category: {category_name}')

            for prompt_data in prompts:
                title = prompt_data['title']
                description = prompt_data.get('description', '')
                use_case = prompt_data.get('use_case', '')
                content = prompt_data['prompt']
                tags = ','.join(prompt_data.get('tags', []))

                prompt, created = Prompt.objects.get_or_create(
                    title=title,
                    defaults={
                        'description': description,
                        'use_case': use_case,
                        'content': content,
                        'author': author,
                        'tags': tags,
                        'language': language,
                    }
                )
                if created:
                    prompt.categories.add(category)
                    self.stdout.write(self.style.SUCCESS(f'Created prompt: {title}'))
                else:
                    # Ensure category relationship exists.
                    prompt.categories.add(category)

                    if update_existing:
                        prompt.description = description
                        prompt.use_case = use_case
                        prompt.content = content
                        prompt.tags = tags
                        prompt.language = language
                        prompt.save(update_fields=['description', 'use_case', 'content', 'tags', 'language', 'updated_at'])
                        self.stdout.write(self.style.SUCCESS(f'Updated prompt: {title}'))
                    else:
                        self.stdout.write(f'Prompt "{title}" already exists, skipping')

        self.stdout.write(self.style.SUCCESS('Import completed successfully'))
