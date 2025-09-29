from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .services import publish_post, get_data


# Create Home page view
def Home(request):
    return render(request, "Home.html")

@csrf_exempt
def post_to_instagram(request):
    if request.method == "POST":
        caption = request.POST.get("caption")
        image_url = request.POST.get("image_url")
        urls = request.build_absolute_uri(image_url)
        res = publish_post(urls, caption)
        return JsonResponse({"status": "ok", "resp": res})
    return render(request, "post_insta.html")

def list_data(request):
    context = {
        "posts": get_data(request)
    }
    return render(request, "Get_data.html", context)