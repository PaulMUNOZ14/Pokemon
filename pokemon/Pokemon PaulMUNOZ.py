from random import randint
from math import floor

class Pokemon():
    def __init__(self, nom, points_de_vie, attaque, défense, vitesse, expérience):
        """
        Entrées :
            - nom             (str) : Nom du Pokemon.
            - points_de_vie   (int) : Nombre de points de vie du Pokemon.
            - attaque         (int) : Nombre de points d'attaque du Pokemon.
            - défense         (int) : Nombre de points de défense du Pokemon.
            - vitesse         (int) : Nombre de points de vitesse du Pokemon.
            - expérience      (int) : Nombre de points d'éxpériences du Pokemon.
        But :
            Assigner les caractéristique du Pokemon.

        Doctest :    
        
        >>> Dracaufeu = Pokemon('Dracaufeu', 78, 84, 79, 100, 80); Dracaufeu.get_nom()
        'Dracaufeu'

        >>> Dracaufeu = Pokemon('Dracaufeu', 78, 84, 79, 100, 80); Dracaufeu.get_pv()
        78

        >>> Dracaufeu = Pokemon('Dracaufeu', 78, 84, 79, 100, 80); Dracaufeu.get_atk()
        84

        >>> Dracaufeu = Pokemon('Dracaufeu', 78, 84, 79, 100, 80); Dracaufeu.get_déf()
        79

        >>> Dracaufeu = Pokemon('Dracaufeu', 78, 84, 79, 100, 80); Dracaufeu.get_speed()
        100

        >>> Dracaufeu = Pokemon('Dracaufeu', 78, 84, 79, 100, 80); Dracaufeu.get_exp()
        80
        """ 
        assert isinstance(nom, str) ,'le nom du pokemon doit être une chaîne de caractère.'
        assert isinstance(points_de_vie, int) ,'le nombre de points de vie du pokemon doit être un entier.'
        assert isinstance(attaque, int) ,"le nombre d'attaque du pokemon doit être un entier."
        assert isinstance(défense, int) ,'le nombre de défense du pokemon doit être un entier.'
        assert isinstance(vitesse, int) ,'le nombre de vitesse du pokemon doit être un entier.'
        assert isinstance(expérience, int) ,"le nombre d'expérience du pokemon doit être un entier."
        self.nom = nom
        self.pv = points_de_vie
        self.atk = attaque
        self.déf = défense
        self.speed = vitesse
        self.exp = expérience

    def __str__(self):
        return f"{self.nom} - PV: {self.pv}, ATK: {self.atk}, DEF: {self.déf}, VIT: {self.speed}, EXP: {self.exp}"

    def get_nom(self):
        """
        But : Retourne le nom du Pokemon.
        """
        return self.nom

    def get_pv(self):
        """
        But : Retourne le nombre de points de vie du Pokemon.
        """
        return self.pv

    def get_atk(self):
        """
        But : Retourne le nombre de points d'attaque du Pokemon.
        """
        return self.atk

    def get_déf(self):
        """
        But : Retourne le nombre de points de défense du Pokemon.
        """
        return self.déf

    def get_speed(self):
        """
        But : Retourne le nombre de points de vitesse du Pokemon.
        """
        return self.speed

    def get_exp(self):
        """
        But : Retourne le nombre de points d'expérience du Pokemon.
        """
        return self.exp

    def change_pv(self, pv):
        """
        Entrée : pv   (int) : Nombre de points de vie qu'on souhaite assigner au Pokemon.
        But : Change le nombre de points de vie du Pokemon.
        """
        assert type(pv) == int, 'le nombre de points de vie du pokemon doit être un entier.'
        self.pv = pv

    def change_exp(self, exp):
        """
        Entrée : exp  (int) : Nombre de points d'expérience qu'on souhaite assigner au Pokemon.
        But : Change le nombre de points d'expérience du Pokemon.
        """
        assert isinstance(exp, int) ,"le nombre d'expérience du pokemon doit être un entier."
        self.exp = exp

    def afficher_stats(self):
        """
        But : Affiche toutes les statistiques du Pokemon.
        """
        print(f'Nom : {self.nom}\nPoints de vie : {self.pv}\nAttaque : {self.atk}\nDéfense : {self.déf}\nVitesse : {self.speed}\nExpérience : {self.exp}')

    def attaquer(self, adversaire):
        """
        Entrée : adversaire  (Pokemon) : Instance de classe de la classe Pokemon du Pokemon adversaire.
        Sortie :
            - self        (Pokemon) : Instance de classe de la classe Pokemon de notre Pokemon
            - adversaire  (Pokemon) : Instance de classe de la classe Pokemon du Pokemon adversaire.
        But : Déterminer si nous pouvons attaquer le Pokemon adverse, si oui, on lui inflige le nombre de nos points
              d'main.py
        """
        assert isinstance(adversaire, Pokemon) ,'le pokemon adverse doit appartenir à la classe "Pokemon"'
        rdm = randint(1, 6)
        if rdm%2==0:
            assaut = (self.get_atk()+rdm)*(self.get_exp()/100)
        else:
            assaut = (self.get_atk()-rdm)*(self.get_exp()/100)
        if adversaire.get_déf() <= assaut:
            adversaire.change_pv(adversaire.get_pv()+adversaire.get_déf()-round(assaut))
            if adversaire.get_pv() < 0:
                adversaire.change_pv(0)
            return self
        else:
            return adversaire

    def choix_premier_a_combattre(self, Pokemon2):
        """
        Entrée : Pokemon2  (Pokemon) : Instance de classe de la classe Pokemon du Pokemon adversaire.
        Sortie :
            - self        (Pokemon) : Instance de classe de la classe Pokemon de notre Pokemon
            - Pokemon2    (Pokemon) : Instance de classe de la classe Pokemon du Pokemon adversaire.
        But : Déterminer quel Pokemon doit commencer le combat.
        """
        assert isinstance(Pokemon2, Pokemon) ,'le pokemon adverse doit appartenir à la classe "Pokemon"'
        if self.get_speed() < Pokemon2.get_speed():
            return Pokemon2, self
        if self.get_speed() > Pokemon2.get_speed():
            return self, Pokemon2
        else:
            rdm = randint(0, 1)
            if rdm == 1:
                return Pokemon2, self
            else:
                return self, Pokemon2
                
    def combat(self, Pokemon2):
        """
        Entrée : Pokemon2  (Pokemon) : Instance de classe de la classe Pokemon du Pokemon adversaire.
        Sortie :
            - print (str) : Affiche le resultat du match.
        But : Faire combattre deux pokemon, déterminer le vainqueur et augmenter ses points d'expérience en conséquence.
        """
        assert isinstance(Pokemon2, Pokemon) ,'le pokemon adverse doit appartenir à la classe "Pokemon"'
        Pokemon1, Pokemon2 = self.choix_premier_a_combattre(Pokemon2)
        aucun_degats = 0
        tour = 0
        while True:
            pv_avant_Pokemon1 = Pokemon1.get_pv()
            pv_avant_Pokemon2 = Pokemon2.get_pv()

            # Le premier Pokémon attaque
            Pokemon1.attaquer(Pokemon2)
            if Pokemon2.get_pv() == 0:
                return f"{Pokemon2.get_nom()} est K.O. ! {Pokemon1.get_nom()} remporte le combat."
                Pokemon1.change_exp(Pokemon1.get_exp()+floor(abs(Pokemon1.get_exp() - Pokemon2.get_exp())/10))
                break

            # Le second Pokémon attaque
            Pokemon2.attaquer(Pokemon1)
            if Pokemon1.get_pv() == 0:
                return f"{Pokemon1.get_nom()} est K.O. ! {Pokemon2.get_nom()} remporte le combat."
                Pokemon2.change_exp(Pokemon2.get_exp()+floor(abs(Pokemon2.get_exp() - Pokemon1.get_exp())/10))
                break

            # Vérifier s'il y a eu des dégâts
            if pv_avant_Pokemon1 == Pokemon1.get_pv() and pv_avant_Pokemon2 == Pokemon2.get_pv():
                aucun_degats += 1
            else:
                aucun_degats = 0

            if aucun_degats >= 5:
                return "Aucun dégât pendant 5 tours consécutifs. Le combat se termine par un match nul."
                break

            tour += 1
                

#Tests :
if __name__=="__main__":
    import doctest
    doctest.testmod()
    
    Dracaufeu = Pokemon('Dracaufeu', 78, 84, 78, 100, 80)
    Flamiaou = Pokemon('Flamiaou', 45, 65, 40, 70, 80)

    assert(Dracaufeu.combat(Flamiaou)) == 'Flamiaou est K.O. ! Dracaufeu remporte le combat.'

    Dracaufeu = Pokemon('Dracaufeu', 78, 1, 78, 100, 80)
    Flamiaou = Pokemon('Flamiaou', 45, 1, 40, 70, 80)

    assert(Dracaufeu.combat(Flamiaou)) == 'Aucun dégât pendant 5 tours consécutifs. Le combat se termine par un match nul.'

    Dracaufeu = Pokemon('Dracaufeu', 78, 1, 1, 100, 80)
    Flamiaou = Pokemon('Flamiaou', 45, 100, 40, 70, 80)
    
    assert(Dracaufeu.combat(Flamiaou)) == 'Dracaufeu est K.O. ! Flamiaou remporte le combat.'
