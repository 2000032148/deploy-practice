"""
URL configuration for practice_site project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.http import HttpResponse
from django.shortcuts import redirect
from django.template import RequestContext, Template
from notes.models import Feedback

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Practice Feedback Form</title>
    <style>
        body { font-family: system-ui, sans-serif; max-width: 520px; margin: 40px auto; padding: 0 16px; background: #f9fafb; color: #111827; }
        .card { background: white; padding: 24px; border-radius: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.08); margin-bottom: 24px; }
        label { display: block; font-weight: 600; margin: 12px 0 6px; }
        input, select, textarea { width: 100%; padding: 10px; border: 1px solid #d1d5db; border-radius: 8px; box-sizing: border-box; font-size: 15px; }
        button { margin-top: 16px; width: 100%; padding: 12px; background: #111827; color: white; border: none; border-radius: 8px; font-size: 16px; font-weight: 600; cursor: pointer; }
        button:hover { background: #374151; }
        .entry { border-bottom: 1px solid #e5e7eb; padding: 12px 0; }
        .entry:last-child { border-bottom: none; }
    </style>
</head>
<body>
    <div class="card">
        <h2>Share Your Feedback</h2>
        <form method="POST">
            {% csrf_token %}
            <label>Your Name</label>
            <input type="text" name="name" placeholder="Enter your name" required>

            <label>Rating</label>
            <select name="rating">
                <option value="5">5 - Excellent</option>
                <option value="4">4 - Good</option>
                <option value="3">3 - Average</option>
                <option value="2">2 - Poor</option>
                <option value="1">1 - Very Bad</option>
            </select>

            <label>Message</label>
            <textarea name="message" rows="3" placeholder="Write your feedback..." required></textarea>

            <button type="submit">Submit Feedback</button>
        </form>
    </div>

    <div class="card">
        <h3>Recent Feedback ({{ entries|length }})</h3>
        {% for item in entries %}
            <div class="entry">
                <strong>{{ item.name }}</strong> — {{ item.rating }}/5<br>
                <p style="margin: 6px 0 0; color: #374151;">{{ item.message }}</p>
            </div>
        {% empty %}
            <p style="color: #6b7280;">No feedback yet. Be the first!</p>
        {% endfor %}
        <p style="margin-top: 16px;"><a href="/admin">Open Admin Panel</a></p>
    </div>
</body>
</html>
"""

def feedback_view(request):
    if request.method == "POST":
        Feedback.objects.create(
            name=request.POST.get("name"),
            rating=int(request.POST.get("rating", 5)),
            message=request.POST.get("message"),
        )
        return redirect("/")

    entries = Feedback.objects.order_by("-created_at")
    template = Template(HTML_PAGE)
    context = RequestContext(request, {"entries": entries})
    return HttpResponse(template.render(context))

urlpatterns = [
    path("", feedback_view),
    path("admin/", admin.site.urls),
]