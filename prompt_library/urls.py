"""
URL configuration for prompt_library project.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns
from .views import HomeView
from prompts.views import PromptListView, PromptDetailView, PromptCreateView, rate_prompt, toggle_favorite
from categories.views import CategoryListView
from comments.views import add_comment
from accounts.views import CustomLoginView, CustomSignupView, CustomPasswordResetView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('i18n/', include('django.conf.urls.i18n')),
    path('account/', include('accounts.urls')),
    path('accounts/login/', CustomLoginView.as_view(), name='account_login'),
    path('accounts/signup/', CustomSignupView.as_view(), name='account_signup'),
    path('accounts/password/reset/', CustomPasswordResetView.as_view(), name='account_reset_password'),
    path('accounts/', include('allauth.urls')),
    path('', HomeView.as_view(), name='home'),
    path('prompts/', PromptListView.as_view(), name='prompt_list'),
    path('prompts/create/', PromptCreateView.as_view(), name='prompt_create'),
    path('prompts/<int:pk>/', PromptDetailView.as_view(), name='prompt_detail'),
    path('prompts/<int:pk>/rate/', rate_prompt, name='rate_prompt'),
    path('prompts/<int:pk>/favorite/', toggle_favorite, name='toggle_favorite'),
    path('prompts/<int:prompt_pk>/comment/', add_comment, name='add_comment'),
    path('categories/', CategoryListView.as_view(), name='category_list'),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
