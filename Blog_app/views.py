from django.shortcuts import render, redirect, get_object_or_404
from .models import Post
from .forms import PostForm, RegistrationForm
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.conf import settings
from django.core.mail import send_mail
import razorpay

# Create your views here.
def post_list(request):
    # Filter out soft-deleted posts
    posts = Post.objects.filter(is_deleted=False)
    return render(request, 'Blog_app/post_list.html', {'posts': posts})

def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            if request.user.is_authenticated:
                post.author = request.user
            else:
                first_user = User.objects.first()
                if first_user:
                    post.author = first_user
                else:
                    return redirect('/admin/login/') # Force login if no fallback user
            post.save()
            return redirect('post_list')
    else:
        form = PostForm()
    return render(request, 'Blog_app/create_post.html', {'form': form})

# Dashboard View
# Ideally requires login, but we'll try to enable it even if not strictly enforced by middleware yet,
# assuming the user might use the admin user we created or anonymous.
# For a proper dashboard, we generally need a specific user. 
# If not logged in, we might show nothing or redirect. 
# Let's use request.user if authenticated, otherwise maybe show all posts or redirect to login.
# Given the prompt context, let's assume usage with the superuser or authenticated user.
def dashboard(request):
    if not request.user.is_authenticated:
        # For simplicity in this demo, redirect to admin login or show empty
        return redirect('/admin/login/?next=/dashboard/')
    
    # Show only user's posts that are NOT deleted
    posts = Post.objects.filter(author=request.user, is_deleted=False)
    return render(request, 'Blog_app/dashboard.html', {'posts': posts})

def edit_post(request, id):
    post = get_object_or_404(Post, id=id)
    # Simple permission check
    # Security: Must be logged in and be the author
    if not request.user.is_authenticated or post.author != request.user:
        return redirect('post_list')

    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = PostForm(instance=post)
    
    return render(request, 'Blog_app/create_post.html', {'form': form, 'is_edit': True})

def delete_post(request, id):
    post = get_object_or_404(Post, id=id)
    if not request.user.is_authenticated or post.author != request.user:
        return redirect('post_list')

    # Soft delete
    post.is_deleted = True
    post.save()
    return redirect('dashboard')

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('dashboard') 
    else:
        form = RegistrationForm()
    return render(request, 'Blog_app/register.html', {'form': form})

# Subscription & Payment Views
def subscription(request):
    return render(request, 'Blog_app/subscription.html')

def payment(request, amount):
    # In a real app, create a Razorpay Order here
    context = {'amount': amount}
    return render(request, 'Blog_app/payment.html', context)

def send_mail_view(request):
    # Simulate sending email after successful payment
    subject = 'Subscription Confirmation'
    message = 'Thank you for subscribing to our blog plans! Your payment was successful.'
    email_from = settings.EMAIL_HOST_USER
    recipient_list = [request.user.email] if request.user.is_authenticated else ['guest@example.com']
    
    send_mail( subject, message, email_from, recipient_list )
    
    return render(request, 'Blog_app/success.html')
