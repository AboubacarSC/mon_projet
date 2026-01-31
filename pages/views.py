from django.shortcuts import render
from django.http import HttpResponse

def home(request):

    html = """
    <h1>🏠 Accueil</h1>
    <nav>
        <a href="/about/">À propos</a> |
        <a href="/services/">Services</a> |
        <a href="/portfolio/">Portfolio</a> |
        <a href="/contact/">Contact</a>
    </nav>
    <p>Bienvenue sur mon site professionnel !</p>
    """
    return HttpResponse(html)


def about(request):

    html = """
    <h1>👤 À propos</h1>
    <a href="/">← Retour accueil</a>
    <p>Développeur Django passionné.</p>
    """
    return HttpResponse(html)

def services(request):

    html = """
    <h1>💼 Nos Services</h1>
    <a href="/">← Retour accueil</a>
    <ul>
        <li>Développement Web</li>
        <li>APIs REST</li>
        <li>Apprentissage Python</li>
    </ul>
    """
    return HttpResponse(html)


def portfolio(request):

    html = """
    <h1>🎨 Portfolio</h1>
    <a href="/">← Retour accueil</a>
    <p>Projets réalisés : E-commerce, Blog, et beaucoup d'autre</p>
    """
    return HttpResponse(html)

def contact(request):

    html = """
    <h1>📧 Contact</h1>
    <a href="/">← Retour accueil</a>
    <p>Email : boubacamarak@gmailcom.com</p>
    <p>Téléphone : 628-20-61-94</p>
    """
    return HttpResponse(html)


