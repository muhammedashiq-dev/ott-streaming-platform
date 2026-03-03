from django.shortcuts import render,get_object_or_404,redirect
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework.response import Response
from rest_framework.status import HTTP_400_BAD_REQUEST,HTTP_404_NOT_FOUND,HTTP_200_OK,HTTP_201_CREATED
from .models import User,Movie,WatchList,WatchHistory
from django.contrib.auth import authenticate,login,logout
from rest_framework.authtoken.models import Token
from .serializers import MovieSerializer,WatchListSerializer,WatchHistorySerializer
from .models import User,Movie,WatchHistory
from django.views.decorators.cache import never_cache
from django.contrib.auth.decorators import login_required
from django.db.models import Q,Count
from django.http import StreamingHttpResponse
import os
import mimetypes

@never_cache
def admin_login(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']
        
        if not email or not password:
            return render(request,'login.html',{
                'error':'email and password is required'
            })
        
        user = authenticate(request,email=email,password=password)
        
        if user is not None:
            if user.is_admin:
                login(request,user)
                return redirect('/movieslist')
            else:
                return render(request,'login.html',{
                    'error' : 'You are not authorized as admin'
                })

        else:
            return render(request,'login.html',{
                'error':'invalid email and password'
            })
    return render(request,'login.html')

@never_cache
@login_required
def reset_pass(request):
    user = request.user
    error = None
    if request.method == 'POST':
        password = request.POST.get('password')
        new_password = request.POST.get('new_password')
        conf_password = request.POST.get('conf_password')
        
        if not password or not new_password or not conf_password:
            error = "All fields are required"
            
        elif not user.check_password(password):
            error = "password is incorrect"
        
        elif new_password != conf_password:
            error = "new password mismatch"
        else:
            user.set_password(new_password)
            user.save()
            return redirect('/')
        
    return render(request,'reset.html',{'error':error})

@never_cache
@login_required
def movies_list(request):
    movies = Movie.objects.all()
     
    query = request.GET.get('q')
    
    if query:
        movies = movies.filter(
            Q(title__icontains = query) |
            Q(genre__icontains = query)
        )

    return render(request,'movies_list.html',{
        'movies': movies
    })
 
@never_cache
@login_required   
def users_list(request):
    users = User.objects.filter(is_admin = 0)
    return render(request,'user_list.html',{'users':users})

@never_cache
@login_required
def user_status(request,id):
    user = get_object_or_404(User, id = id)
    if user.is_active == 1:
        user.is_active = 0
    else:
        user.is_active = 1
    user.save()
    return redirect('/userlist')

@never_cache
@login_required
def report(request):
    movies = (
        Movie.objects
        .annotate(view_count = Count('watchhistory'))
        .order_by('-view_count')
    )
    return render(request,'report.html',{'movies':movies})

@never_cache
@login_required
def user_history(request,id):
    user = get_object_or_404(User, id = id)
    movies = WatchHistory.objects.filter(user_id = id)
    return render(request,'user_history.html',
                  {'movies':movies,'user':user})

@never_cache
@login_required
def movie_view(request,id):
    movie = get_object_or_404(Movie,id=id)
    return render(request,'view.html',{'movie':movie})

@never_cache
@login_required
def edit_movie(request,id):
    
    movie = get_object_or_404(Movie,id = id)
    if request.method == 'POST':
        movie.title = request.POST.get('title')
        movie.description = request.POST.get('description')
        movie.genre = request.POST.get('genre')
        movie.duration = request.POST.get('duration')
        
        if 'image' in request.FILES:
            movie.thumbnail = request.FILES.get('image')
        if 'video' in request.FILES:
            movie.video = request.FILES['video']  
        
        movie.save()
        return redirect('/movieslist') 
    
    return render(request,'edit.html',{'movie' : movie})

@never_cache
@login_required
def create_movie(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        genre = request.POST.get('genre')
        duration = request.POST.get('duration')
        thumbnail = request.FILES.get('thumbnail')
        video = request.FILES.get('video')
        
        Movie.objects.create(
            title = title,
            description = description,
            genre = genre,
            duration = duration,
            thumbnail = thumbnail,
            video = video
        )        
        return redirect('/movieslist')
    
    return render(request,'create.html')

@never_cache
@login_required
def delete_movie(request,id):
    movie = get_object_or_404(Movie,id = id)
    movie.delete()
    return redirect('/movieslist')

@never_cache  
@login_required
def logout_view(request):
    logout(request)
    return redirect('/')

@login_required
def stream_movie(request, id):
    movie = get_object_or_404(Movie, id=id)
    file_path = movie.video.path
    file_size = os.path.getsize(file_path)
    content_type, _ = mimetypes.guess_type(file_path)

    range_header = request.headers.get('Range', None)
    start = 0
    end = file_size - 1

    if range_header:
        range_value = range_header.replace('bytes=', '').split('-')
        start = int(range_value[0])
        if range_value[1]:
            end = int(range_value[1])

    length = end - start + 1

    def file_iterator(path, offset, length, chunk_size=8192):
        with open(path, 'rb') as f:
            f.seek(offset)
            remaining = length
            while remaining > 0:
                chunk = f.read(min(chunk_size, remaining))
                if not chunk:
                    break
                remaining -= len(chunk)
                yield chunk

    response = StreamingHttpResponse(
        file_iterator(file_path, start, length),
        status=206 if range_header else 200,
        content_type=content_type or 'video/mp4',
    )

    response['Content-Length'] = str(length)
    response['Accept-Ranges'] = 'bytes'
    response['Content-Range'] = f'bytes {start}-{end}/{file_size}'

    return response

@api_view(['POST'])
@permission_classes((AllowAny,))
def Signup(request):
        email  = request.data.get("email")
        password = request.data.get("password")
        name = request.data.get("name")
        if not name or not email or not password:
            return Response({'errors':{'non_field':['All fields are required']}},status=HTTP_400_BAD_REQUEST)
        if User.objects.filter(email=email).exists():
            return  Response({'errors':{'email':['Email already exist']}},status=HTTP_400_BAD_REQUEST)
        user = User.objects.create_user(email=email,password=password)
        user.name = name
        user.save()
        return Response({'message':'user created successsfully'} ,status =HTTP_201_CREATED)
    

    
@api_view(["POST"])
@permission_classes([AllowAny])
def Login(request):
    email = request.data.get("email")
    password = request.data.get("password")
    if email is None or password is None:
        return Response({'errors': 'please provide both email and password'},status= HTTP_400_BAD_REQUEST)
    user = authenticate(email = email, password = password)
    if not user:
        return Response({'errors':"invalid credentials"},status=HTTP_404_NOT_FOUND)
    token, _ = Token.objects.get_or_create(user=user)
    return Response({'token': token.key},status=HTTP_200_OK)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def movie_list(request):
    movies = Movie.objects.all()
    serializer = MovieSerializer(movies,many=True)
    return Response(serializer.data)
    
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def movie_detail(request,id):
    movie = get_object_or_404(Movie,id=id)
    serializer = MovieSerializer(movie)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_watchlist(request):
    watchlist = WatchList.objects.filter(user=request.user)
    serializer = WatchListSerializer(watchlist,many=True)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_to_watchlist(request,movie_id):
    movie = get_object_or_404(Movie,id = movie_id)
    WatchList.objects.get_or_create(
        user = request.user,
        movie = movie
    )
    return Response({'message' : 'Added to watchlist'},status=HTTP_200_OK)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_watchlist(request,movie_id):
    WatchList.objects.filter(
        user = request.user,
        movie_id = movie_id
    ).delete()
    return Response({'message':'Removed from watchlist'})

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_watchhistory(request,movie_id):
    WatchHistory.objects.filter(
        user = request.user,
        movie_id = movie_id
    ).delete()
    return Response({"message":"Removed from history"})

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_watch_history(request,movie_id):
    movie = get_object_or_404(Movie,id = movie_id)
    
    WatchHistory.objects.update_or_create(
        user = request.user,
        movie = movie
    )
    return Response({'message':'watch history updated'},status=HTTP_200_OK)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_watch_history(request):
    history = WatchHistory.objects.filter(user = request.user)
    serializer = WatchHistorySerializer(history,many=True)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def change_password(request):
    user = request.user
    
    old_password = request.data.get("old_password")
    new_password = request.data.get("new_password")
    confirm_password = request.data.get("confirm_password")
    
    if not old_password or not new_password or not confirm_password:
        return Response({'message':'All fields are required'},status=HTTP_400_BAD_REQUEST)
    
    if not user.check_password(old_password):
        return Response({'message':'password is incorrect'},status=HTTP_400_BAD_REQUEST)
    
    if new_password != confirm_password:
        return Response({'message':'password mismatch'},status=HTTP_400_BAD_REQUEST)
    
    user.set_password(new_password)
    user.save()
    
    return Response({
        'message':'Password changed successfully'
    },status=HTTP_200_OK)
    
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_user(request):
        request.user.auth_token.delete()
        
        return Response({"detail":"Logged out successfully"},status=HTTP_200_OK)
    