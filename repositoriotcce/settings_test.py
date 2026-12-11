from django.core.exceptions import ImproperlyConfigured

from .settings import *

PASSWORD_HASHERS = [
    'django.contrib.auth.hashers.MD5PasswordHasher',
]

TEST_DATABASE_URL = env('TEST_DATABASE_URL', default=None)
if TEST_DATABASE_URL:
    test_database = env.db_url('TEST_DATABASE_URL')
    if test_database['ENGINE'] != 'django.db.backends.postgresql':
        raise ImproperlyConfigured('TEST_DATABASE_URL deve apontar para PostgreSQL.')
    DATABASES['default'] = test_database

if DATABASES['default']['ENGINE'] == 'django.db.backends.postgresql':
    DATABASES['default'].setdefault('TEST', {})['NAME'] = 'test_repositoriotcce'
