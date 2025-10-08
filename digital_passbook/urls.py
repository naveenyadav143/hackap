from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from django.conf.urls.i18n import i18n_patterns

# API URLs
api_urls = [
    path('', include('core.urls')),  # includes router API endpoints only
]

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(api_urls)),  # all API endpoints under /api/
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('i18n/', include('django.conf.urls.i18n')),  # language switcher
]

# Template / frontend URLs wrapped in i18n_patterns
urlpatterns += i18n_patterns(
    path('', include('core.urls')),  # core app template views
)
