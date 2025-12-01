from django.shortcuts import render
from dashboard_app import home_utils, search_utils, paper_utils, author_utils, authors
def home(request):
    return home_utils.DomainAnalysis(request)

def profile(request):
    return render(request, "profile.html")

def search(request):
    #query = request.GET.get("q", "")
    return search_utils.Search_Query(request)#, {"query": query, "results": []})

def paper_detail(request):
    return paper_utils.Render_Paper(request)

def author_detail(request):
    return author_utils.Render_Author(request)

def render_authors(request):
   return authors.Render_Author(request)

def login_view(request):
    return render(request, "login.html")

def signup_view(request):
    return render(request, "signin.html")