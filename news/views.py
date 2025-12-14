from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import State, District, News
from .forms import NewsForm
from .decorators import uploader_required


@login_required
def news_list(request):
    news = News.objects.all()
    states = State.objects.all()
    districts = District.objects.none()
    
    state_id = request.GET.get('state')
    district_id = request.GET.get('district')
    
    if state_id:
        news = news.filter(state_id=state_id)
        districts = District.objects.filter(state_id=state_id)
    
    if district_id:
        news = news.filter(district_id=district_id)
    
    context = {
        'news_list': news,
        'states': states,
        'districts': districts,
        'selected_state': int(state_id) if state_id else None,
        'selected_district': int(district_id) if district_id else None,
    }
    return render(request, 'news/news_list.html', context)


@login_required
def news_detail(request, pk):
    news = get_object_or_404(News, pk=pk)
    return render(request, 'news/news_detail.html', {'news': news})


@login_required
@uploader_required
def upload_news(request):
    if request.method == 'POST':
        form = NewsForm(request.POST)
        if form.is_valid():
            news = form.save(commit=False)
            news.uploaded_by = request.user
            news.save()
            messages.success(request, 'News article published successfully!')
            return redirect('news:news_list')
    else:
        form = NewsForm()
    
    states = State.objects.all()
    return render(request, 'news/upload_news.html', {'form': form, 'states': states})


def get_districts(request):
    state_id = request.GET.get('state_id')
    districts = District.objects.filter(state_id=state_id).values('id', 'name')
    return JsonResponse(list(districts), safe=False)
