from abc import ABC, abstractmethod

class ComposantAudio(ABC):

	def __init__(self, titre: str):
		self._titre = titre

	@abstractmethod
	def nombre_pistes(self) -> int:
		"""Retourne le nombre de pistes du composant audio."""
		pass

	@abstractmethod
	def get_titre(self) -> str:
		"""Retourne le titre du composant audio."""
		pass

	@abstractmethod
	def duree_totale(self) -> float:
		"""Retourne la durée totale du composant audio en secondes."""
		pass

	@abstractmethod
	def afficher(self, indent: int = 0) -> None:
		"""Affiche les informations du composant audio avec indentation."""
		pass