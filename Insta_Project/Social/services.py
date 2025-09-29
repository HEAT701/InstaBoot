import requests
from django.conf import settings
from django.shortcuts import render
ACCESS_TOKEN = settings.INSTAGRAM_ACCESS_TOKEN
USER_ID = settings.INSTAGRAM_USER_ID

def publish_post(image_url: str, caption: str):
    """
    Create and publish an Instagram post
    """
    # Step 1: Create media container
    create_url = f"https://graph.facebook.com/v19.0/{USER_ID}/media"
    params = {
        "image_url": image_url,
        "caption": caption,
        "access_token": ACCESS_TOKEN
    }
    create_resp = requests.post(create_url, params=params).json()

    container_id = create_resp.get("id")
    if not container_id:
        return {"error": create_resp}

    # Step 2: Publish media container
    publish_url = f"https://graph.facebook.com/v19.0/{USER_ID}/media_publish"
    publish_params = {
        "creation_id": container_id,
        "access_token": ACCESS_TOKEN
    }
    publish_resp = requests.post(publish_url, params=publish_params).json()

    return publish_resp


def get_data(request):
    url = f"https://graph.facebook.com/v19.0/{USER_ID}/media"
    params = {
        "fields": "id,caption,media_url,permalink,timestamp",
        "access_token": ACCESS_TOKEN
    }
    resp = requests.get(url, params=params).json()
    
    # Extract the 'data' list
    posts = resp.get("data", [])
    print(posts)
    # Pass posts to template
    return posts