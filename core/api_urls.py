from rest_framework.routers import DefaultRouter
from .views import ProjetoViewSet

router = DefaultRouter()
router.register(r'projetos', ProjetoViewSet)

urlpatterns = router.urls
