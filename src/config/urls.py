from django.urls import include, path

from config import views

urlpatterns = [
    path("", views.home, name="home"),
    path("", include("accounts.urls")),
    path("wardrobe/", include("wardrobe.urls")),
    path("outfits/", include("outfits.urls")),
    path("planner/", include("planner.urls")),
    path("insights/", include("insights.urls")),
    path("staff/", include("staff.urls")),
]

handler403 = "config.views.error_403"
handler404 = "config.views.error_404"
handler500 = "config.views.error_500"
