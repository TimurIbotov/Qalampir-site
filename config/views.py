from django.shortcuts import render, get_object_or_404

from rest_framework import generics, viewsets, permissions
from rest_framework.authentication import TokenAuthentication
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticatedOrReadOnly,IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Post, Category
from .serializers import WomenSerializer,CategorySerializer


class WomenAPIListPagination(PageNumberPagination):
    page_size = 3
    page_size_query_param = 'page_size'
    max_page_size = 33


class WomenAPIList(generics.ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = WomenSerializer
    pagination_class = WomenAPIListPagination
    permission_classes = (IsAuthenticatedOrReadOnly,)


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = WomenSerializer
    # lookup_field = "slug"
    permission_classes = (IsAuthenticated,)
    # authentication_classes = (TokenAuthentication,)

    def get_object(self):
        lookup = self.kwargs.get('pk')
        return get_object_or_404(Post, pk=lookup) if lookup.isdigit() \
            else get_object_or_404(Post, slug=lookup)

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.views = instance.views + 1
        instance.save(update_fields=['views'])
        return super().retrieve(request, *args, **kwargs)


class CatAPIListPagination(PageNumberPagination):
    page_size = 33
    page_size_query_param = 'page_size'


class CatAPIList(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    pagination_class = CatAPIListPagination


class PostByCategoryAPIView(generics.ListAPIView):
    serializer_class = CategorySerializer


    def get_queryset(self):
        slug = self.kwargs['slug']  # /category/<slug>/
        return Post.objects.filter(category__slug=slug)


# class MyPosts(APIView):
#     permission_classes = [IsAuthenticated]
#
#     def get(self, request):
#         if request.user.is_superuser:
#             queryset = Post.objects.all()
#         elif request.user.is_staff:
#             queryset = Post.objects.filter(author=request.user)
#
#         serializer = WomenSerializer(queryset, many=True)
#         return Response(serializer.data)
#
# class MyPosts(APIView):
#     # permission_classes = [IsAuthenticated]
#     permission_classes = [permissions.IsAuthenticatedOrReadOnly]
#
#     def get_queryset(self):
#         user = self.request.user
#
#         # Суперюзер видит всё
#         if user.is_superuser:
#             return Post.objects.all()
#
#         # Staff видит только свои посты
#         if user.is_staff:
#             return Post.objects.filter(author=user)
#
#         # Обычный юзер может видеть все
#         return Post.objects.all()

    # def get(self, request):
    #     # Суперюзер видит всё
    #     if request.user.is_superuser:
    #         queryset = Post.objects.all()
    #
    #     # Staff или обычный юзер → видят только свои посты
    #     else:
    #         queryset = Post.objects.filter(author=request.user)
    #
    #     serializer = WomenSerializer(queryset, many=True)
    #     return Response(serializer.data)

