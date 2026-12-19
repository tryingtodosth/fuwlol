"""What the Dyżurnet.pl package says — the facts a person sends under their own name.

Each of these was wrong until 2026-12-19: the address was not the one Dyżurnet publishes,
the link used a numeric id the site answers with 404, the uploader's details sat under a
heading that read as the reporter's, and the Criminal Code paragraph was the wrong one.
"""
import json
import os
from pathlib import Path

from django.conf import settings
from django.test import override_settings

from archive.models import Comment
from .nask import build_package, render_text
from .services import create_escalation
from .tests import Base

SITE = 'https://fuw.example'


@override_settings(FUWLOL_SITE_URL=SITE)
class NaskPackageTests(Base):
    def package(self, target):
        return build_package(create_escalation(target, self.trusted, 'bardzo złe'))

    def test_it_is_addressed_to_the_mailbox_and_form_dyzurnet_publishes(self):
        self.assertEqual(self.package(self.post)['where_to_send'], {
            'form': 'https://dyzurnet.pl/formularz-zgloszeniowy', 'email': 'dyzurnet@dyzurnet.pl'})

    def test_a_post_is_linked_by_slug(self):
        package = self.package(self.post)
        self.assertEqual(package['target']['url'], f'{SITE}/wpis/{self.post.slug}')
        self.assertIn(f'Adres treści: {SITE}/wpis/{self.post.slug}\n', render_text(package))

    def test_a_comment_is_linked_under_its_post(self):
        comment = Comment.objects.create(post=self.post, author=self.plain, body='złe')
        package = self.package(comment)
        self.assertEqual(package['target']['url'], f'{SITE}/wpis/{self.post.slug}#komentarze')
        self.assertEqual(package['target']['id'], comment.pk)

    def test_a_chat_message_is_linked_in_the_chat(self):
        self.assertEqual(self.package(self.msg)['target']['url'], f'{SITE}/czat#m{self.msg.pk}')

    def test_a_manifest_frozen_before_the_slug_was_recorded_still_links(self):
        comment = Comment.objects.create(post=self.post, author=self.plain, body='złe')
        for target, key, tail in ((comment, 'post_slug', '#komentarze'), (self.post, 'slug', '')):
            esc = create_escalation(target, self.trusted, 'bardzo złe')
            path = Path(settings.EVIDENCE_ROOT) / str(esc.pk) / 'manifest.json'
            old = json.loads(path.read_text())
            del old[key]
            os.chmod(path, 0o600)
            path.write_text(json.dumps(old))
            self.assertEqual(build_package(esc)['target']['url'], f'{SITE}/wpis/{self.post.slug}{tail}')

    def test_the_text_names_the_uploader_as_the_uploader_and_the_right_paragraph(self):
        text = render_text(self.package(self.post))
        self.assertIn('DANE UŻYTKOWNIKA, KTÓRY ZAMIEŚCIŁ TREŚĆ (art. 18 DSA):\n  Konto: ola', text)
        self.assertNotIn('ZGŁASZAJĄCEGO', text)
        self.assertIn('art. 202 § 4a i 4b k.k.', text)
