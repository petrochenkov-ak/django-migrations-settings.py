import setuptools

SECRET_KEY = '42'

INSTALLED_APPS = [
    'django.contrib.auth',
    'django.contrib.contenttypes'
]+list(filter(
    lambda p:'.' not in p,
    setuptools.find_packages()
))
