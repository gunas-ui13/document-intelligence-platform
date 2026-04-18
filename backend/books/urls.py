from django.urls import path
from .views import BookListCreateView, ChatQueryView

urlpatterns = [
    # GET: List all books | POST: Add a new book
    path('api/books/', BookListCreateView.as_view(), name='book-list'),
    
    # POST: Ask a question (RAG endpoint)
    path('api/chat/', ChatQueryView.as_view(), name='chat-query'),
]