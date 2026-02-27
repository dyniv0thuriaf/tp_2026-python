from pypymusic.models import Artist, Album, Song
from datetime import date


def seed_music_data():
    # 1. Création des Artistes
    rihana = Artist.objects.get_or_create(
        last_name="Rihana",
        first_name="",
        join_date=date(2010, 5, 20),
        published=True
    )[0]

    stromae = Artist.objects.get_or_create(
        last_name="Stromae",
        first_name="Paul",
        join_date=date(2013, 8, 15),
        published=True
    )[0]

    daft = Artist.objects.get_or_create(
        last_name="Punk",
        first_name="Daft",
        join_date=date(1997, 1, 1),
        published=False
    )[0]

    # 2. Création des Albums
    album1 = Album.objects.get_or_create(name="Anti", artist=rihana)[0]
    album2 = Album.objects.get_or_create(name="Racine Carrée", artist=stromae)[0]
    album3 = Album.objects.get_or_create(name="Discovery", artist=daft)[0]

    # 3. Création des Chansons (durée en secondes)
    Song.objects.get_or_create(album=album1, name="Work", duration=219)
    Song.objects.get_or_create(album=album2, name="Papaoutai", duration=232)
    Song.objects.get_or_create(album=album2, name="Tous les mêmes", duration=213)
    Song.objects.get_or_create(album=album3, name="One More Time", duration=320)

    print("Catalogue PyPyMusic généré avec succès !")