import random
class Character:
    ID=0
    def __init__(self, team):
        self.team = team
        self.ID +=1
        self.id = self.ID

    
class Hero(Character):
    def __init__(self, team):
        super().__init__(team)
        self.level = 1

    def increase_level(self):
        self.level +=1
        print(f"Герой {self.id} команды {self.team} повысил уровень до {self.level}")
  

class Soldier(Character):
    def __init__(self, team):
        super().__init__(team)
    
    def follow_hero (self, hero):
        print (f"Солдат {self.id} следует за героем {hero.id} команды {hero.team}")

hero1 = Hero("Команда 1")
hero2 = Hero("Команда 2")
print(f"Созданы герои: {hero1.id} (Команда 1) и {hero2.id} (Команда 2)")

team1_soldiers=[]
team2_soldiers=[]

num_soldiers = random.randint(5,15)
for i in range (num_soldiers):
    team=random.choice(["Команда 1", "Команда 2"])
    soldier = Soldier(team)

    if team=="Команда 1": 
        team1_soldiers.append(soldier)
    else:
        team2_soldiers.append(soldier)

    print(f"Создан солдат {soldier.id} ({team})")

print(f"Солдат в Команде 1: {len(team1_soldiers)}")
print(f"Солдат в Команде 2: {len(team2_soldiers)}")

if len(team1_soldiers) > len(team2_soldiers):
    hero1.increase_level()
    print("Победила команда 1")
elif len(team2_soldiers)> len(team1_soldiers):
    hero2.increase_level()
    print("Победила команда 1")
else:
    print("Ничья")
    
if team1_soldiers:
    first_soldier = team1_soldiers[0]
    first_soldier.follow_hero(hero1)

    print (f"Герой: {hero1.id}")
    print(f"Солдат: {first_soldier.id}")
else:
    print("В команде 1 нет солдат для отправки за героем")
    