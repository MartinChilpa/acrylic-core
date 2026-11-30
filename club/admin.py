from django.contrib import admin
from .models import Club, Feedback, Player, TrackPublishedLink

@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    # Campos que se muestran en la lista (clonando el estilo de Artist)
    list_display = ['club_name', 'stadium_name', 'user', 'is_active', 'portal_web']
    
    # Buscador potente para encontrar clubes rápido
    search_fields = ['club_name', 'stadium_name', 'user__email']
    
    # Filtros laterales
    list_filter = ['is_active']
    
    # Para que el selector de usuario sea por ID/Buscador y no un desplegable pesado
    raw_id_fields = ['user']

    # IMPORTANTE: Aquí definimos qué campos aparecen en el formulario de "Add Club"
    fields = [
        'user',
        'club_name',
        'country',
        'slug',
        'stadium_name',
        'portal_web',
        'team_name',
        'tagline',
        'colors',
        'auth_promo',
        'sidenav',
        'instagram_url',
        'tiktok_url',
        'youtube_url',
        'other_url',
        'is_active',
    ]


@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ["name", "club", "nationality", "is_active"]
    search_fields = ["name", "club__club_name"]
    list_filter = ["club", "nationality", "is_active"]
    raw_id_fields = ["club"]


@admin.register(TrackPublishedLink)
class TrackPublishedLinkAdmin(admin.ModelAdmin):
    list_display = ["track", "club", "platform", "url", "created"]
    search_fields = ["track__name", "track__isrc", "club__club_name", "url"]
    list_filter = ["platform", "club", "created"]
    raw_id_fields = ["club", "track"]


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ['uuid', 'user', 'club', 'email', 'email_sent', 'submitted_at', 'created']
    search_fields = ['uuid', 'user__email', 'email', 'message', 'club__club_name']
    list_filter = ['email_sent', 'submitted_at', 'created']
    readonly_fields = ['uuid', 'user', 'club', 'email_sent', 'email_error', 'submitted_at', 'created', 'updated']
    raw_id_fields = ['user', 'club']
