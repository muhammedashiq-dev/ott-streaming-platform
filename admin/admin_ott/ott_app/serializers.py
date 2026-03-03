from rest_framework import serializers
from .models import Movie,WatchList,WatchHistory

class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = '__all__'
        
class WatchListSerializer(serializers.ModelSerializer):
    movie = MovieSerializer(read_only = True)
    
    class Meta:
        model = WatchList
        fields = ['id','movie']
        
class WatchHistorySerializer(serializers.ModelSerializer):
    movie = MovieSerializer(read_only = True)
    
    class Meta:
         model = WatchHistory
         fields = ['id','movie','watched_at']