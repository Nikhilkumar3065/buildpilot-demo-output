from django.db import models


class Client(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Project(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('on_hold', 'On Hold'),
        ('cancelled', 'Cancelled'),
    ]

    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='projects')
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    keywords = models.CharField(max_length=500, blank=True, help_text="Comma-separated keywords")
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Request(models.Model):
    CLASSIFICATION_CHOICES = [
        ('bug', 'Bug'),
        ('feature', 'Feature'),
        ('question', 'Question'),
        ('task', 'Task'),
        ('other', 'Other'),
    ]

    SOURCE_CHOICES = [
        ('manual', 'Manual'),
        ('automatic', 'Automatic'),
        ('api', 'API'),
    ]

    REVIEW_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('needs_review', 'Needs Review'),
    ]

    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='requests')
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='requests')
    title = models.CharField(max_length=255)
    content = models.TextField()
    classification = models.CharField(max_length=50, choices=CLASSIFICATION_CHOICES, default='other')
    classification_source = models.CharField(max_length=50, choices=SOURCE_CHOICES, default='manual')
    review_status = models.CharField(max_length=50, choices=REVIEW_STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
