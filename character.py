class character:
    def __init__(self, username):
        self._username = username
        self.__hp = 100
        self.__mana = 100
        self.__damage = 5
        self._str = 0   # strength
        self._vit = 0   # vitality
        self._int = 0   # intelligence
        self._agi = 0   # agility

    # Getters and setters
    def getUsername(self):
        return self._username

    def setUsername(self, new_username):
        self._username = new_username

    def getHp(self):
        return self.__hp

    def setHp(self, new_hp):
        self.__hp = new_hp

    def getDamage(self):
        return self.__damage

    def setDamage(self, new_damage):
        self.__damage = new_damage

    def getStr(self):
        return self._str

    def setStr(self, new_str):
        self._str = new_str

    def getVit(self):
        return self._vit

    def setVit(self, new_vit):
        self._vit = new_vit

    def getInt(self):
        return self._int

    def setInt(self, new_int):
        self._int = new_int

    def getAgi(self):
        return self._agi

    def setAgi(self, new_agi):
        self._agi = new_agi

    def reduceHp(self, damage_amount):
        self.__hp -= damage_amount

    def addHp(self, heal_amount):
        self.__hp += heal_amount