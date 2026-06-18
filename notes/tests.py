from django.test import TestCase
from django.urls import reverse
from .models import Note


class NoteUseCaseTests(TestCase):
    """Tests for core use-case scenarios in the Sticky Notes app."""

    def setUp(self):
        """Create a sample note for tests that need existing data."""
        self.note = Note.objects.create(
            title="Test Note", content="This is a test note."
        )

    # ---------------------------------------------------------
    # USE CASE 1: Create a new note
    # ---------------------------------------------------------
    def test_create_note(self):
        """User can create a new note via the create view."""
        response = self.client.post(
            reverse("note_create"),
            {"title": "New Note", "content": "Content for new note."},
        )

        self.assertEqual(response.status_code, 302)  # redirect after success
        self.assertEqual(Note.objects.count(), 2)
        self.assertTrue(Note.objects.filter(title="New Note").exists())

    # ---------------------------------------------------------
    # USE CASE 2: View a note
    # ---------------------------------------------------------
    def test_view_note_detail(self):
        """User can view the details of a specific note."""
        response = self.client.get(reverse("note_detail", args=[self.note.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")
        self.assertContains(response, "This is a test note.")

    # ---------------------------------------------------------
    # USE CASE 3: Update a note
    # ---------------------------------------------------------
    def test_update_note(self):
        """User can update an existing note."""
        response = self.client.post(
            reverse("note_update", args=[self.note.pk]),
            {"title": "Updated Title", "content": "Updated content."},
        )

        self.assertEqual(response.status_code, 302)

        self.note.refresh_from_db()
        self.assertEqual(self.note.title, "Updated Title")
        self.assertEqual(self.note.content, "Updated content.")

    # ---------------------------------------------------------
    # USE CASE 4: Delete a note
    # ---------------------------------------------------------
    def test_delete_note(self):
        """User can delete a note."""
        response = self.client.get(reverse("note_delete", args=[self.note.pk]))

        self.assertEqual(response.status_code, 302)
        self.assertFalse(Note.objects.filter(pk=self.note.pk).exists())

    # ---------------------------------------------------------
    # USE CASE 5: List all notes
    # ---------------------------------------------------------
    def test_list_notes(self):
        """User can view the list of all notes."""
        response = self.client.get(reverse("note_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")
