from django.contrib import admin
from django.urls import include, path
from django.contrib.auth.views import LoginView, LogoutView

from bookapp import views

from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

router = DefaultRouter(trailing_slash=False)
router.register("books", views.BookViewSet)
router.register("authors", views.AuthorViewSet)

urlpatterns = [
    path('form', views.BookCreate.as_view(), name='form'),
    path('list', views.BookList.as_view(), name='book_list'),
    path('<int:pk>/edit', views.BookUpdate.as_view(), name='book_edit'),
    path('<int:pk>/delete', views.BookDelete.as_view(), name='book_delete'),
    path('<int:pk>/detail', views.BookDetail.as_view(), name='book_detail'),
    path('register', views.register, name='register'),
    path('login', LoginView.as_view(template_name = 'bookapp/form.html', redirect_authenticated_user = True), name='login'),
    path('logout', LogoutView.as_view(), name='logout'),
    #path('api/', include(router.urls))
    path('api/books', views.BookListCreateView.as_view(), name="books_api"),
    path('api/books/<int:pk>', views.BookRUDView.as_view(), name="books_rud"),
    path('api/register', views.RegisterView.as_view(), name="api_register"),
    path('api/login', views.CustomTokenView.as_view(), name="api_login"),
    path('api/refresh', TokenRefreshView.as_view(), name="api_refresh")
]