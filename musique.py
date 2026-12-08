# ============================================================
# musique.py
# Système de gestion de musique — SoundBox
# ============================================================
# Ce code a été écrit rapidement. Il fonctionne, mais il est
# difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================

from models.composite.composant_audio import ComposantAudio
from models.composite.feuille_audio import Chanson
from models.composite.composite_audio import Album, Playlist

# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":
    # Chansons
    s1 = Chanson("Bohemian Rhapsody", "Queen",   354.0)
    s2 = Chanson("We Will Rock You",  "Queen",   122.0)
    s3 = Chanson("Thriller",          "Jackson", 358.0)
    s4 = Chanson("Billie Jean",       "Jackson", 294.0)
    s5 = Chanson("Hotel California",  "Eagles",  391.0)

    # Album
    album_queen = Album("Greatest Hits", "Queen")
    album_queen.ajouter(s1)
    album_queen.ajouter(s2)

    album_jackson = Album("Thriller", "Michael Jackson")
    album_jackson.ajouter(s3)
    album_jackson.ajouter(s4)

    # Playlist simple
    ma_playlist = Playlist("Soirée Classic Rock")
    ma_playlist.ajouter(album_queen)
    ma_playlist.ajouter(album_jackson)
    ma_playlist.ajouter(s5)

    # Playlist imbriquée (1 niveau — fonctionne mais c'est fragile)
    mega_playlist = Playlist("Méga soirée")
    mega_playlist.ajouter(ma_playlist)
    mega_playlist.ajouter(s5)

    # Affichage
    mega_playlist.afficher()
    print()
    print(f"Durée totale : {mega_playlist.duree_totale():.0f} s")
    print(f"Nombre de pistes : {mega_playlist.nombre_pistes()}")