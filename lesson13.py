class Phone:
    def call(self, number):
        print('Звонок на телефон')

class Camera:
    def take_photo(self):
        print("Сделать фото")

class Mp3:
    def play_music(self):
        print("Проиграть музыку")

class Nokia(Phone, Camera, Mp3):
    def __init__(self, song, model, photo, caller ):
        self.model = model
        self.song = song
        self.photo = photo
        self.caller = caller

    def info(self):
        print(f'Модель телефон линейки Nokia {self.model}')

class Human:
    def say_hello(self):
        print('Привет')

class Friends(Human):
    def say_hello(self):
        print('Привет, друг!')

class GirlFriend(Human):
    def say_hello(self):
        print('Привет, девочка!')

class Collegues(Human):
    def say_hello(self):
        print('Привет, дружище!')

class Child(GirlFriend,Friends,Collegues):
    pass


kid = Child()
kid.say_hello()