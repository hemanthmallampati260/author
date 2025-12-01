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
    name = request.GET.get("name")
    if not name:
        # Optional: redirect or show error if DOI is missing
        return render(request, "author.html", {"error": "No Author provided."})

    author = get_object_or_404(Authors, name=name)
    id = author.id
    papers = []
    topics = []
    total_citations = 0
   
    if author:
        papers_doi = Author_Papers.objects.filter(author_id=author).values_list("doi", flat=True).distinct()
        papers = Papers.objects.filter(doi__in=papers_doi).distinct().order_by("-citations_count").distinct()
    else:
        papers=[]
        
    if papers:
        keyword_ids = Keywords_Paper.objects.filter(doi__in=papers).values_list("keyword_id", flat=True)
        keywords = Keywords.objects.filter(id__in=keyword_ids)
        
        # Count keywords by their 'keyword' field (the string)
        keyword_counts = Counter([k.keyword for k in keywords])
        top_topics = keyword_counts.most_common(10)
    else:
        topics=[]
                    
    total_citations = papers.aggregate(total=Sum("citations_count"))["total"] or 0
                    
                    
    context = {
        "author": author,
        "papers": papers,
        "top_topics": top_topics,
        "total_citations": total_citations,
    }
    return render(request, "author.html", context)