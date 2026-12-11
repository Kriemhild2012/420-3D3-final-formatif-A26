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


TYPES = {
    "album" : Album,
    "playlist" : Playlist,
    "chanson" : Chanson
}


def creer_composant(type_composant : str , donnees: dict) -> ComposantAudio:
    for type_name, type_class in TYPES.items():
        if type_composant.lower() == type_name:
            return type_class(**donnees)
    else:
        raise ValueError(f"Type de composant inconnu : {type_composant}")




# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":
    # Chansons
    s1 = creer_composant("chanson", {"titre": "Bohemian Rhapsody", "artiste": "Queen", "duree": 354.0})
    s2 = creer_composant("chanson", {"titre": "We Will Rock You", "artiste": "Queen", "duree": 122.0})
    s3 = creer_composant("chanson", {"titre": "Thriller", "artiste": "Jackson", "duree": 358.0})
    s4 = creer_composant("chanson", {"titre": "Billie Jean", "artiste": "Jackson", "duree": 294.0})
    s5 = creer_composant("chanson", {"titre": "Hotel California", "artiste": "Eagles", "duree": 391.0})

    # Album
    album_queen = creer_composant("album", {"titre": "Greatest Hits", "artiste": "Queen"})
    album_queen.ajouter(s1)
    album_queen.ajouter(s2)

    album_jackson = creer_composant("album", {"titre": "Thriller", "artiste": "Michael Jackson"})
    album_jackson.ajouter(s3)
    album_jackson.ajouter(s4)

    # Playlist simple
    ma_playlist = creer_composant("playlist", {"titre": "Soirée Classic Rock"})
    ma_playlist.ajouter(album_queen)
    ma_playlist.ajouter(album_jackson)
    ma_playlist.ajouter(s5)

    # Playlist imbriquée (1 niveau — fonctionne mais c'est fragile)
    mega_playlist = creer_composant("playlist", {"titre": "Méga soirée"})
    mega_playlist.ajouter(ma_playlist)
    mega_playlist.ajouter(s5)

    # Affichage
    mega_playlist.afficher()
    print()
    print(f"Durée totale : {mega_playlist.duree_totale():.0f} s")
    print(f"Nombre de pistes : {mega_playlist.nombre_pistes()}")