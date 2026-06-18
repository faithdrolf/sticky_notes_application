from django.db import models


class Note(models.Model):
    """
    Model representing a sticky note.

    Fields:
    - title: Short title of the note.
    - content: Main text content of the note.
    - created_at: Timestamp when the note was created.
    """

    title = models.CharField(max_length=255)
    content = models.TextField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        """Return a human-readable representation of the note."""
        return self.title
