class Voiture:
    """Classe de modélisation pour gérer les véhicules de type Voiture."""

    def __init__(self):
        """Constructeur de la classe Voiture."""
        self._marque = "générique"
        self._modele = "inconnu"
        self._vitesse = 0.0
        self._vitesse_max = 130
        self._nb_portes = 3
        self._nb_places = 4
        self._couleur = "Blanche"
        self._peinture = "Brillante"
        self._puissance = 0
        self._etat = "ARRET"

    def __str__(self):
        """Affichage des membres de l'objet avec les valeurs associées."""
        return "{obj.__class__} {obj.__dict__}".format(obj=self)

    def get_marque(self):
        return self._marque

    def set_marque(self, value):
        self._marque = value

    def get_modele(self):
        return self._modele

    def set_modele(self, value):
        self._modele = value

    def get_vitesse(self):
        return self._vitesse

    def set_vitesse(self, value):
        if value < 0:
            value = 0.0  # Pas de vitesse négative
        self._vitesse = value

    def get_vitesse_max(self):
        return self._vitesse_max

    def set_vitesse_max(self, value):
        if value <= 0:
            value = 1  # Pas de valeur négative ou nulle
        self._vitesse_max = value

    def get_nb_portes(self):
        return self._nb_portes

    def set_nb_portes(self, value):
        if value < 0:
            value = 0  # Pas de valeur négative
        self._nb_portes = value

    def get_nb_places(self):
        return self._nb_places

    def set_nb_places(self, value):
        if value < 0:
            value = 0  # Pas de valeur négative
        self._nb_places = value

    def get_couleur(self):
        return self._couleur

    def set_couleur(self, value):
        self._couleur = str(value).lower()  # Mise en minuscule

    def get_peinture(self):
        return self._peinture

    def set_peinture(self, value):
        self._peinture = value

    @property
    def puissance(self):
        return self._puissance

    @puissance.setter
    def puissance(self, value: int):
        if value < 0:
            value = 0  # Pas de valeur négative
        self._puissance = value

    @property
    def etat(self):
        """Propriété en lecture seule pour consulter l'état."""
        return self._etat

    def _set_etat(self, value: str):
        """Mutateur interne pour modifier l'état de la voiture."""
        self._etat = str(value).upper()  # Mise en majuscule

    def demarrer(self):
        """Action de démarrage de la voiture."""
        if self.etat == "ARRET":
            self._set_etat("DEMARRE")
            self._vitesse = 0.0

    def arreter(self):
        """Action d'arrêt (coupure moteur) de la voiture."""
        if self.etat in ("DEMARRE", "ROULE") and self._vitesse == 0:
            self._set_etat("ARRET")

    def accelerer(self, vitesse_cible=0, duree=1):
        """Action d'accélération jusqu'à une vitesse cible en km/h."""
        if self.etat != "ARRET" and vitesse_cible > self._vitesse:
            if vitesse_cible <= self._vitesse_max:
                self._vitesse = vitesse_cible
            else:
                self._vitesse = self._vitesse_max
            if self._vitesse > 0:
                self._set_etat("ROULE")

    def freiner(self, vitesse_cible=0, duree=1):
        """Action de freinage jusqu'à une vitesse cible en km/h."""
        if self.etat != "ARRET" and vitesse_cible < self._vitesse:
            if vitesse_cible > 0:
                self._vitesse = vitesse_cible
                self._set_etat("ROULE")
            else:
                self._vitesse = 0.0
                self._set_etat("DEMARRE")