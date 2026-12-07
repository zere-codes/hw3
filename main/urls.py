from django.contrib import admin
from django.urls import path, include, URLPattern
from . import views
from .views import DevsView, DevView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from . import views

app_name = 'main'

urlpatterns=[
    path('', views.AppListView.as_view(), name='index'),
    path('hw/', views.hw, name='hw'),
    path('about/',views.AboutView.as_view(), name='about'),
    path('reviews/', views.reviews, name='reviews'),
    path('category/<int:category_id>/', views.category_detail, name='category'),
    path('category/edit/', views.category_names, name='category_names'),

    path('app_detail/<int:app_id>/<str:app_name>/', views.AppDetailView.as_view(), name='app_detail'),
    path('free/', views.free, name='free'),
    path('new/', views.new, name='new'),
    path('api/review_detail/<int:review_id>/', views.review_detail, name='review_detail'),
    path('cheap/', views.cheap_apps, {'max_price':500}, name='cheap_apps'),
    path('premium/', views.cheap_apps, {'min_price': 5000}, name='premium_apps'),
    path('add_review/<int:app_id>/<str:app_name>/', views.add_review, name='add_review'),
    path('edit_app/<int:app_id>/<str:app_name>/', views.edit_app, name='edit_app'),
    path('register/', views.register, name='register'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('logout/', views.LogoutView.as_view(), name='logout'),
    path('add_app/', views.add_app, name='add_app'),
    path('my_apps/', views.my_apps, name='my_apps'),
    path(
        'password-reset/',
        views.StorePasswordResetView.as_view(),
        name='password_reset'
    ),
    path(
        'password-reset/done/',
        views.StorePasswordResetDoneView.as_view(),
        name='password_reset_done'
    ),
    path(
        'reset/<uidb64>/<token>/',
        views.StorePasswordResetConfirmView.as_view(),
        name='password_reset_confirm'
    ),
    path(
        'reset/complete/',
        views.StorePasswordResetCompleteView.as_view(),
        name='password_reset_complete'
    ),

    path('favorites/', views.favorites, name='favorites'),
    path('app/<int:app_id>/<str:app_name>/favorite/', views.toggle_favorite_app, name='toggle_favorite_app'),

    path('discount/', views.discount, name='discount'),
    path('category/<int:category_id>/close/', views.close_category, name='close_category'),

    path('add_to_cart/<int:app_id>/', views.add_to_cart, name='add_to_cart'),
    path('shopping_cart/', views.shopping_cart, name='shopping_cart'),
    path('devs/', DevsView.as_view(), name='devs'),
    path('devs/<str:username>/', DevView.as_view(), name='dev'),
    path('api/apps/<int:app_id>/reviews/', views.api_app_reviews, name='api_app_reviews'),
    path('api/shopping_cart/', views.api_shopping_cart, name='api_shopping_cart'),
    path('api/token/', TokenObtainPairView.as_view(), name='token'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),


]


















