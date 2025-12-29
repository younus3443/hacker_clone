# comments/views.py
from django.shortcuts import redirect, get_object_or_404, render
from django.contrib.auth.decorators import login_required
from core.models import Submission
from .models import Comment

@login_required
def add_comment(request, submission_id):
    submission = get_object_or_404(Submission, id=submission_id)
    
    if request.method == "POST":
        content = request.POST.get("content")
        parent_id = request.POST.get("parent_id")  # for nested comments
        parent = Comment.objects.get(id=parent_id) if parent_id else None
        if content:
            Comment.objects.create(
                submission=submission,
                author=request.user,
                text=content,
                parent=parent
            )
        return redirect('item', id=submission.id)
    
    # fetch comments for display
    


def item_detail(request, id):
    submission = get_object_or_404(Submission, id=id)
    comments = Comment.objects.filter(submission=submission, parent=None)
    return render(request, 'item_detail.html', {'submission': submission, 'comments': comments})

def show_comments(request):
    comments = (
        Comment.objects
        .select_related("author", "submission",)
        .order_by("-created_at")
    )

    return render(
        request,
        "comments/show_comment.html",
        {"comments": comments}
    )
