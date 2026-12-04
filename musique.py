# ============================================================
# musique.py
# Système de gestion de musique — SoundBox
# ============================================================
# Ce code a été écrit rapidement. Il fonctionne, mais il est
# difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================


# ============================================================
# Chanson
# ============================================================

class Chanson:
    def __init__(self, titre: str, artiste: str, duree: float):
        self._titre   = titre
        self._artiste = artiste
        self._duree   = duree   # en secondes

    @property
    def titre(self) -> str:
        return self._titre

    @property
    def artiste(self) -> str:
        return self._artiste

    def duree_totale(self) -> float:
        return self._duree

    def nombre_pistes(self) -> int:
        return 1

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self._duree), 60)
        print(f"{prefix}🎵 {self._titre} — {self._artiste}  ({mins}:{secs:02d})")


# ============================================================
# Album
# ============================================================

class Album:
    def __init__(self, titre: str, artiste: str):
        self._titre    = titre
        self._artiste  = artiste
        self._chansons = []   # NOTE : ne peut contenir que des Chanson

    @property
    def titre(self) -> str:
        return self._titre

    def ajouter(self, chanson: Chanson) -> None:
        self._chansons.append(chanson)

    def duree_totale(self) -> float:
        # Copier-coller de Playlist.duree_totale — redondant !
        total = 0.0
        for c in self._chansons:
            total += c.duree_totale()
        return total

    def nombre_pistes(self) -> int:
        # Copier-coller de Playlist.nombre_pistes — redondant !
        count = 0
        for c in self._chansons:
            count += c.nombre_pistes()
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self.duree_totale()), 60)
        print(f"{prefix}💿 {self._titre} — {self._artiste}  ({mins}:{secs:02d} / {self.nombre_pistes()} pistes)")
        for c in self._chansons:
            c.afficher(indent + 1)


# ============================================================
# Playlist
# ============================================================

class Playlist:
    def __init__(self, nom: str):
        self._nom      = nom
        self._elements = []   # NOTE : ne peut contenir que des Chanson ou Album

    @property
    def nom(self) -> str:
        return self._nom

    def ajouter(self, element) -> None:
        self._elements.append(element)

    def duree_totale(self) -> float:
        # Même calcul que Album.duree_totale — dupliqué !
        total = 0.0
        for e in self._elements:
            total += e.duree_totale()
        return total

    def nombre_pistes(self) -> int:
        # Même calcul que Album.nombre_pistes — dupliqué !
        count = 0
        for e in self._elements:
            count += e.nombre_pistes()
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self.duree_totale()), 60)
        print(f"{prefix}📋 Playlist : {self._nom}  ({mins}:{secs:02d} / {self.nombre_pistes()} pistes)")
        for e in self._elements:
            e.afficher(indent + 1)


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

    # Playlist
    ma_playlist = Playlist("Soirée Classic Rock")
    ma_playlist.ajouter(album_queen)
    ma_playlist.ajouter(album_jackson)
    ma_playlist.ajouter(s5)

    # Affichage
    ma_playlist.afficher()
    print()
    print(f"Durée totale : {ma_playlist.duree_totale():.0f} s")
    print(f"Nombre de pistes : {ma_playlist.nombre_pistes()}")