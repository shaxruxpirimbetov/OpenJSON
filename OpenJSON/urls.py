from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)
from django.contrib import admin
from django.urls import path, re_path, include
from django.conf import settings
from django.conf.urls.static import static
from apps.user.views import AllAPIView

# handler404 = 'apps.user.views.custom_404'

urlpatterns = [
    # re_path(r"^.*$", AllAPIView.as_view()),
    path("admin/", admin.site.urls),
    path("api/user/", include("apps.user.urls")),
    path("api/post/", include("apps.post.urls")),
    
    path("api/token/", TokenObtainPairView.as_view()),
    path("api/refresh/", TokenRefreshView.as_view()),
]

urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)