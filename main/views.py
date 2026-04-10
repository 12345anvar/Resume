from django.shortcuts import redirect, render
from django.utils import translation
from .models import Project

SUPPORTED_LANGUAGES = {'en', 'ru'}
DEFAULT_LANGUAGE = 'en'


def _normalize_language(lang):
    return lang if lang in SUPPORTED_LANGUAGES else DEFAULT_LANGUAGE


def _activate_language(request, lang):
    current_language = _normalize_language(lang)
    translation.activate(current_language)
    request.LANGUAGE_CODE = current_language
    request.session['site_language'] = current_language
    request.session['django_language'] = current_language
    return current_language


def _render_page(request, template_name, lang, context=None):
    current_language = _activate_language(request, lang)
    page_context = {
        'current_language': current_language,
    }
    if context:
        page_context.update(context)
    return render(request, template_name, page_context)


def redirect_to_language_root(request):
    saved_language = request.session.get('site_language', DEFAULT_LANGUAGE)
    return redirect('home', lang=_normalize_language(saved_language))


def switch_language(request):
    target_language = _normalize_language(request.POST.get('language'))
    next_path = request.POST.get('next') or '/'

    request.session['site_language'] = target_language
    request.session['django_language'] = target_language

    path_parts = next_path.strip('/').split('/')
    if path_parts and path_parts[0] in SUPPORTED_LANGUAGES:
        path_parts[0] = target_language
        translated_path = '/' + '/'.join(part for part in path_parts if part) + '/'
    elif next_path == '/':
        translated_path = f'/{target_language}/'
    else:
        translated_path = f'/{target_language}{next_path if next_path.startswith("/") else "/" + next_path}'

    return redirect(translated_path)


def home(request, lang):
    projects = Project.objects.all()[:3]
    return _render_page(request, 'home.html', lang, {'projects': projects})


def about(request, lang):
    return _render_page(request, 'about.html', lang)


def projects(request, lang):
    projects = Project.objects.all()
    return _render_page(request, 'projects.html', lang, {'projects': projects})


def resume(request, lang):
    return _render_page(request, 'resume.html', lang)


def contact(request, lang):
    return _render_page(request, 'contact.html', lang)
