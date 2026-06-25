import random
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Book, ISBN

def generate_isbn():
    # Generate a realistic ISBN-13 format: 978-X-XX-XXXXXX-X
    prefix = "978"
    group = str(random.randint(0, 9))
    publisher = f"{random.randint(10, 99):02d}"
    title_num = f"{random.randint(100000, 999999):06d}"
    check = str(random.randint(0, 9))
    return f"{prefix}-{group}-{publisher}-{title_num}-{check}"

@receiver(post_save, sender=Book)
def create_book_isbn(sender, instance, created, **kwargs):
    if created:
        if not hasattr(instance, 'isbn'):
            ISBN.objects.create(
                book=instance,
                author_title=f"Mr./Ms. {instance.user.username}" if instance.user else "Unknown Author",
                book_title=instance.title,
                isbn_number=generate_isbn()
            )
