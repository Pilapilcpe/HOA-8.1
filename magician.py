from novice import novice

class magician(novice):
    def __init__(self, username):
        super().__init__(username)
        self.setInt(10)
        self.setVit(5)
        self.setHp(self.getHp() + self.getVit())

    def heal(self):
        self.addHp(self.getInt())
        print(f"{self.getUsername()} performed Heal! +{self.getInt()}")

    def magicAttack(self, character):
        new_damage = self.getDamage() + self.getInt()
        character.reduceHp(new_damage)
        print(f"{self.getUsername()} performed Magic Attack! - {new_damage}")