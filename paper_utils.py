import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "dashboard.settings")  # Adjust if your settings module is named differently
django.setup()

from django.shortcuts import render
from django.db.models import Q
from django.shortcuts import render, get_object_or_404
from .models import Papers, Authors, Keywords, Author_Papers, Keywords_Paper
from urllib.parse import unquote

def Render_Paper(request):
    doi = request.GET.get("doi")
    if not doi:
        # Optional: redirect or show error if DOI is missing
        return render(request, "paper.html", {"error": "No DOI provided."})

    paper = get_object_or_404(Papers, doi=doi)

    authors = []
    topics = []
    
   
    if paper:
        author_ids = Author_Papers.objects.filter(doi=paper).values_list("author_id", flat=True).distinct()
        authors = Authors.objects.filter(id__in=author_ids).distinct().order_by("name").distinct()
    else:
        authors=[]
        
    if paper:
        keyword_ids = Keywords_Paper.objects.filter(doi=paper).values_list("keyword_id", flat=True).distinct()
        topics = Keywords.objects.filter(id__in=keyword_ids).distinct().order_by("keyword").distinct()
    else:
        topics=[]
                    
    context = {
        "paper": paper,
        "authors": authors,
        "topics": topics,
    }
    return render(request, "paper.html", context)