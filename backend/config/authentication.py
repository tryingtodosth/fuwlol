"""The archive's default authentication: DRF's token and session classes, except that a WUM
account (a `User` with a `wum.WumProfile`, `wum.rules.is_wum_account`) is nobody here.

The two populations share the user table and DRF's token table, so without this a token from
`/api/wum/auth/login/` would sign its holder in to every archive endpoint as a plain user. Here it
reads as no credentials at all (`None`, not a 401): a public archive page answers it as it answers
anybody, and a members-only one says "not signed in". The views under `/api/wum/` name their own
`TokenAuthentication` and are untouched by this; so are feedback, newsletter, survey and vetdir.
"""
from rest_framework.authentication import SessionAuthentication, TokenAuthentication


def _archive_only(result):
    if result is None:
        return None
    from wum.rules import is_wum_account  # here, not at import: settings load this module early
    return None if is_wum_account(result[0]) else result


class ArchiveTokenAuthentication(TokenAuthentication):
    def authenticate(self, request):
        return _archive_only(super().authenticate(request))


class ArchiveSessionAuthentication(SessionAuthentication):
    def authenticate(self, request):
        return _archive_only(super().authenticate(request))
