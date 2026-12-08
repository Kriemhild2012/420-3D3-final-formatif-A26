from models.composite.composant_audio import ComposantAudio

class FeuilleAudio(ComposantAudio):
	pass

class Chanson(FeuilleAudio):
	def __init__(self, titre: str, artiste: str, duree: float):
		super().__init__(titre)
		self._artiste = artiste
		self._duree = duree

	def nombre_pistes(self) -> int:
		return 1

	def get_titre(self) -> str:
		return self._titre

	def duree_totale(self) -> float:
		return self._duree

	def afficher(self, indent: int = 0) -> None:
		print(" " * indent + f"{self.get_titre()} par {self._artiste} (Durée: {self.duree_totale()}s)")