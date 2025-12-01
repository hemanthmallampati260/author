import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "dashboard.settings")  # Adjust if your settings module is named differently
django.setup()

from django.shortcuts import render
from django.db.models import Q, Sum
from collections import Counter
from django.shortcuts import render, get_object_or_404
from .models import Papers, Authors, Keywords, Author_Papers, Keywords_Paper
from urllib.parse import unquote

def Render_Author(request):
    Author_list = Authors.objects.all()
    author_citations = {} 

    for author in Author_list:

        if author:
            id = author.id
            papers_doi = Author_Papers.objects.filter(author_id=id).values_list("doi", flat=True).distinct()
            papers = Papers.objects.filter(doi__in=papers_doi).distinct().order_by("-citations_count").distinct()
        else:
           papers=[]
        
        if papers:
            keyword_ids = Keywords_Paper.objects.filter(doi__in=papers).values_list("keyword_id", flat=True)
            keywords = Keywords.objects.filter(id__in=keyword_ids)

        else:
            topics=[]
                    
        total_citations = papers.aggregate(total=Sum("citations_count"))["total"] or 0
        author_citations[author.name] = total_citations
    return render(request, "authors.html", {"author_citations": author_citations}) 



             