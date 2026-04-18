import requests
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Book
from .serializers import BookSerializer
from .rag_service import RAGService

rag = RAGService()

class BookListCreateView(APIView):
    def get(self, request):
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            book = serializer.save()
            if book.description:
                rag.add_to_index(book.id, book.description, {"title": book.title})
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ChatQueryView(APIView):
    def post(self, request):
        question = request.data.get('question')
        if not question:
            return Response({"error": "No question provided"}, status=400)
        
        # 1. Retrieve the most relevant chunks
        context_chunks = rag.query_books(question)
        context_text = "\n".join(context_chunks)
        
        # 2. Simplified Prompt (Better for local models like Mistral 7B)
        prompt = (
            f"Use this context to answer: {context_text}\n\n"
            f"Question: {question}"
        )
        
        try:
            # 3. Request to LM Studio (using 127.0.0.1 and lower temperature)
            response = requests.post(
                "http://127.0.0.1:1234/v1/chat/completions",
                json={
                    "messages": [
                        {"role": "user", "content": prompt}
                    ],
                    "temperature": 0.1, # Lower temp = more stable/less random
                    "max_tokens": 300
                },
                timeout=120  # Increased to 2 mins for slower CPU/GPU inference
            )
            
            # Extract data
            res_json = response.json()
            answer = res_json['choices'][0]['message']['content']
            
        except Exception as e:
            # Fallback for errors or timeouts
            answer = (
                f"Note: Found sources, but LLM server error occurred. "
                f"Sources suggest information about: {context_text[:100]}..."
            )

        return Response({
            "answer": answer,
            "context": context_chunks
        })