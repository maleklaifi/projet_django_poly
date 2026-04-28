from django.shortcuts import render, redirect, get_object_or_404
from .models import Film
from .forms import FilmForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views import generic
class SignUpView(generic.CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'
# 1. READ & SEARCH : Display list and handle search bonus
@login_required
def liste_films(request):
    query = request.GET.get('q') # Get the search term from the URL
    if query:
        # Filter films where the title contains the search term (case-insensitive)
        films = Film.objects.filter(title__icontains=query)
    else:
        films = Film.objects.all()
    
    return render(request, 'catalogue/liste.html', {'films': films, 'query': query})

# 2. CREATE : Add a new film
@login_required
def ajouter_film(request):
    if request.method == "POST":
        form = FilmForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('liste_films')
    else:
        form = FilmForm()
    return render(request, 'catalogue/formulaire.html', {'form': form})

# 3. UPDATE : Edit an existing film
@login_required
def modifier_film(request, pk):
    film = get_object_or_404(Film, pk=pk)
    if request.method == "POST":
        form = FilmForm(request.POST, request.FILES, instance=film)
        if form.is_valid():
            form.save()
            return redirect('liste_films')
    else:
        form = FilmForm(instance=film)
    return render(request, 'catalogue/formulaire.html', {'form': form})

# 4. DELETE : Remove a film
@login_required
def supprimer_film(request, pk):
    film = get_object_or_404(Film, pk=pk)
    if request.method == "POST":
        film.delete()
        return redirect('liste_films')
    return render(request, 'catalogue/supprimer.html', {'film': film})