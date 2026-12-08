from abc import ABC, abstractmethod
from typing import override
from models.composite.composant_audio import ComposantAudio

class Composite(ComposantAudio):
	def __init__(self, titre: str):
		super().__init__(titre)
		self._enfants = []

	def ajouter(self, composant: ComposantAudio) -> None:
		"""Ajoute un composant audio à la collection."""
		self._enfants.append(composant)

	def retirer(self, composant: ComposantAudio) -> None:
		"""Retire un composant audio de la collection."""
		self._enfants.remove(composant)

	def nombre_pistes(self) -> int:
		"""Retourne le nombre total de pistes dans la collection."""
		return sum(enfant.nombre_pistes() for enfant in self._enfants)

	@override
	def get_titre(self) -> str:
		return self._titre

	@override
	def duree_totale(self) -> float:
		"""Retourne la durée totale de tous les composants audio dans la collection."""
		return sum(enfant.duree_totale() for enfant in self._enfants)

	@override
	def afficher(self, indent: int = 0) -> None:
		"""Affiche les informations du composite audio avec indentation."""
		print(" " * indent + f"{self.get_titre()} (Durée totale: {self.duree_totale()}s)")
		for enfant in self._enfants:
			enfant.afficher(indent + 2)

class Album(Composite):
	def __init__(self, titre: str, artiste: str):
		super().__init__(titre)
		self._artiste = artiste

	@override
	def afficher(self, indent: int = 0) -> None:
		print(" " * indent + f"💿 {self.get_titre()} par {self._artiste} (Durée totale: {self.duree_totale()}s / {self.nombre_pistes()} pistes)")
		for enfant in self._enfants:
			enfant.afficher(indent + 2)

class Playlist(Composite):

	@override
	def afficher(self, indent: int = 0) -> None:
		print(" " * indent + f"📋 {self.get_titre()} (Durée totale: {self.duree_totale()}s / {self.nombre_pistes()} pistes)")
		for enfant in self._enfants:
			enfant.afficher(indent + 2)