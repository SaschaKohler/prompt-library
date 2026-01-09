from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.views.decorators.http import require_POST
from django.template.loader import render_to_string
from .models import Comment
from .forms import CommentForm
from prompts.models import Prompt

@require_POST
def add_comment(request, prompt_pk):
    prompt = get_object_or_404(Prompt, pk=prompt_pk)
    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.user = request.user
        comment.prompt = prompt
        comment.save()
        # Render the comment HTML
        html = render_to_string('comments/comment.html', {'comment': comment}, request=request)
        return HttpResponse(html)
    return HttpResponse('Invalid form', status=400)
