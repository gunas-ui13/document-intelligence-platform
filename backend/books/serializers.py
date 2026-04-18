from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        # This will include all fields from your Book model (title, author, etc.)
        fields = '__all__'