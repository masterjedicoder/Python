import random
import datetime

class Game:
    def __init__(self, start_date):
        self.locations = ['Middle-class Area', 'Upper-class Area', 'Main Street Area', 'Outlying Area', 'Factory Area', 'Mountain Area', 'Hidari Wakibara', 'Tonari Machi', 'Mt. Ikkoku', 'Toi', 'Oshimai', 'Mt. Owari', 'Saiki\'s Home', 'School', 'Cafe', 'Park', 'Mall', 'Beach']
        self.nuisances = {
            'Nendou': 'loud and friendly, but often misunderstood due to his intimidating appearance',
            'Kaidou': 'delusional and dramatic, believes he has superpowers and often gets into trouble',
            'Hairo': 'energetic and righteous, always stands up for what he believes in but can be too intense',
            'Teruhashi': 'popular and self-absorbed, believes everyone adores her and gets upset when they don\'t',
            'Kuboyasu': 'former delinquent trying to be calm, struggles to control his anger and often breaks things',
            'Mera': 'poor and always hungry, works multiple jobs to support her family and is always looking for food',
            'Saiki\'s Parents': 'loving and supportive, but often embarrass Saiki with their antics',
            'Aren': 'kind and friendly, but his lack of common sense often leads to misunderstandings'
        }
        self.current_location = 0
        self.caught = False
        self.powers = ['Teleportation', 'Telepathy', 'Psychometry', 'X-Ray Vision', 'Clairvoyance', 'Hypnosis', 'Time Travel', 'Invisibility', 'Mind Control', 'Levitation', 'Pyrokinesis']
        self.date = start_date

    def start_game(self):
        print("Welcome to the world of Saiki K. You are Saiki and you have to navigate your way home from school without running into any nuisances.")
        while self.current_location < len(self.locations) - 1 and not self.caught:
            print("You are currently at " + self.locations[self.current_location] + ".")
            nuisance, personality = random.choice(list(self.nuisances.items()))
            print("Oh no! " + nuisance + " is here. They're " + personality + ".")
            power = input("Which power do you want to use to avoid " + nuisance + "? (Teleportation/Telepathy/Psychometry/X-Ray Vision/Clairvoyance/Hypnosis/Time Travel/Invisibility/Mind Control/Levitation/Pyrokinesis) ").title()
            if power in self.powers:
                print("You used your " + power + " to avoid " + nuisance + ".")
                if power == 'Teleportation' and random.random() < 0.3:  # 30% chance of getting caught
                    print("Oh no! Someone saw you using your psychic abilities. Game over.")
                    self.caught = True
                elif power == 'Hypnosis' and random.random() < 0.5:  # 50% chance of getting caught
                    print("Oh no! Your hypnosis didn't work. " + nuisance + " noticed you and you had to spend some time dealing with them.")
                    self.current_location += 1
            else:
                print("You don't have that power. " + nuisance + " noticed you and you had to spend some time dealing with them.")
                self.current_location += 1
        if not self.caught:
            print("You finally made it home. Good job!")

game = Game(datetime.date.today())
game.start_game()
