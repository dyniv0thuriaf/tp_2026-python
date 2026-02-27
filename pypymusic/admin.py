from django.contrib import admin
from .models import Artist, Album, Song

# --- Bonus : Personnalisation globale ---
admin.site.site_header = "PYPYMusic administration"
admin.site.index_title = "Gestion du catalogue musical"


@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    # FULL NAME, JOIN DATE, PUBLISHED
    list_display = ('full_name', 'join_date', 'published')
    # Recherche par nom et filtres par statut
    search_fields = ('first_name', 'last_name')
    list_filter = ('published',)


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ('name', 'artist', 'release_date')
    # Auto-complétion pour l'artiste (lié au search_fields de ArtistAdmin)
    autocomplete_fields = ['artist']


@admin.register(Song)
class SongAdmin(admin.ModelAdmin):
    list_display = ('name', 'album', 'duration_ms')
    # Filtres par nom d'Album et nom d'Artiste
    list_filter = ('album__name', 'album__artist__last_name')

    def duration_ms(self, obj):
        # Formatage en millisecondes
        return f"{obj.duration * 1000} ms"

    duration_ms.short_description = 'Durée (ms)'