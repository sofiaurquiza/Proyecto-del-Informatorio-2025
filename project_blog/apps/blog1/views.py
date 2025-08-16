from django.shortcuts import render
from django.http import HttpResponse
from .models import Post, User, Comentario
from django.views.generic import ListView, DetailView, DeleteView , CreateView, UpdateView
from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404, redirect
from django.forms import modelform_factory 
from .forms import CreatePostForm, UpdatePostForm

def mostrarPosts(request):
    posts = Post.objects.all()
    posts_sep = " "
    for post in posts:
        posts_sep += f"{post.titulo}<br>"
    return HttpResponse(posts_sep)


def mostrarUsuarios(request):
    usuarios = Post.objects.all()
    return HttpResponse(usuarios)

def filtrarPostID(request):
    posts = Post.objects.filter(id=11)
    return HttpResponse(posts)

def eliminarPost(request):
    post = Post.objects.get(id=1)
    post.delete()

    return HttpResponse("Post Eliminado")


def agregarPost(request):
    creador = User.objects.get(id=2)
    post = Post(autor=creador, titulo="Queja", contenido="No estoy de acuerdo con los profesores privados")
    post.save()

    return HttpResponse("Post agregado")

def mostrarPostMenorID(request):
    posts = Post.objects.filter(id__lt=5).order_by("id")
    posts_sep = " "
    for post in posts:
        posts_sep += f"ID: {post.id}-->{post.titulo}<br>"
    return HttpResponse(posts_sep)

class PostListView(ListView):
    model = Post
    template_name = "post_list.html"
    context_object_name = 'posts'

class PostDetailView(DetailView):
    model = Post
    template_name = "post_detail.html"
    context_object_name = 'posts'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        ComentarioForm = modelform_factory(Comentario, fields=['contenido'])
        context['form'] = ComentarioForm()
        return context

class PostDeleteView(DeleteView):
        model = Post
        template_name = "post_confirm_delete.html"
        success_url = reverse_lazy('post-list')

def post_delete (request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        post.delete()
        return redirect("post-list")
    return render(request, 'post_confirm_delete.html', {'post': post})

class ComentarioCreateView(CreateView):
    model = Comentario
    fields = ['contenido']
    template_name = 'blog1/post-detail.html'

    def form_valid(self, form):
        form.instance.autor = self.request.user
        form.instance.post_id = self.kwargs["pk"]

        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('post-detail', kwargs={'pk': self.kwargs['pk']})
    
class PostCreateView(CreateView):
    model = Post
    form_class = CreatePostForm
    template_name = 'post_form.html'

class PostUpdateView(UpdateView):
    model = Post
    form_class = UpdatePostForm
    template_name = 'post_update_form.html'
    success_url = reverse_lazy('post-list')

    def get_object(self, queryset=None):
        return get_object_or_404(Post, pk=self.kwargs['pk'])