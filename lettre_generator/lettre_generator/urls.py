from django.urls import path, include
from django.views.static import serve
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('api/', include('api.urls')),
    path('', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'welcome.html'}, name='home'),
    path('index.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'index.html'}, name='generator'),
    path('about.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'about.html'}, name='about'),
    path('faq.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'faq.html'}, name='faq'),
    path('contact.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'contact.html'}, name='contact'),
    path('terms.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'terms.html'}, name='terms'),
    path('privacy.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'privacy.html'}, name='privacy'),
    path('candidature.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'candidature.html'}, name='candidature'),
    path('select.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'select.html'}, name='select'),
    path('demission.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'demission.html'}, name='demission'),
    path('recommandation.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'recommandation.html'}, name='recommandation'),
    path('refus.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'refus.html'}, name='refus'),
    path('excuse.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'excuse.html'}, name='excuse'),
    path('augmentation.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'augmentation.html'},  name='augmentation'),
    path('contestation.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'contestation.html'}, name='contestation'),
    path('demande_bourse.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'demande_bourse.html'},name='demande_bourse'),
    path('demande_stage.html', serve,{'document_root': settings.STATICFILES_DIRS[0], 'path': 'demande_stage.html'},name='demande_stage'),
    path('reorientation.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'reorientation.html'},name='reorientation'),
    path('motivation_ecole.html', serve,{'document_root': settings.STATICFILES_DIRS[0], 'path': 'motivation_ecole.html'},name='motivation_ecole'),
    path('misedemeure.html', serve,{'document_root': settings.STATICFILES_DIRS[0], 'path': 'misedemeure.html'},name='misedemeure'),
    path('avocat.html', serve,{'document_root': settings.STATICFILES_DIRS[0], 'path': 'avocat.html'},name='avocat'),
    path('temoignage.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'temoignage.html'}, name='temoignage'),
    path('plainte.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'plainte.html'}, name='plainte'),
    path('cv.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'cv.html'}, name='cv'),
    path('cv_simple.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'cv_simple.html'}, name='cv_simple'),
    path('cdd.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'cdd.html'}, name='cdd'),
    path('cdi.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'cdi.html'}, name='cdi'),
    path('fonctionnel.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'fonctionnel.html'}, name='fonctionnel'),
    path('technique.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'technique.html'}, name='technique'),
    path('projet.html', serve,  {'document_root': settings.STATICFILES_DIRS[0], 'path': 'projet.html'}, name='projet'),
    path('devis1.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'devis1.html'}, name='devis1'),
    path('devis2.html', serve, {'document_root': settings.STATICFILES_DIRS[0], 'path': 'devis2.html'},     name='devis2'),


] + static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])