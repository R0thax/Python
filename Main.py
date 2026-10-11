
import time

passLengthGuessed = False
GuesedLen = None

ostateczneHaslo = None


class Main:
    class Blue:
        _password = ""

        @staticmethod
        def PasswordInput():
            try:
                with open("haslo.txt", "r", encoding="utf-8") as file:
                    content = file.read()
            except FileNotFoundError:
                content = ""

            if content == "":
                print("Brak hasła.")

                while not content:
                    content = input("Podaj nowe hasło: ")

                with open("haslo.txt", "w", encoding="utf-8") as file:
                    file.write(content)

            Main.Blue._password = content

        @staticmethod
        def CheckGuess():
            global passLengthGuessed

            if GuesedLen == len(Main.Blue._password):
                passLengthGuessed = True
                print(f"Blue: trafiono długość {GuesedLen}!")
            else:
                passLengthGuessed = False


    class Red:
        _next_guess = 1

        @staticmethod
        def passBreaker():
            global GuesedLen

            GuesedLen = Main.Red._next_guess

            print(f"Red: sprawdzam długość {GuesedLen}")

            Main.Red._next_guess += 1


    @staticmethod
    def run():
        Main.Blue.PasswordInput()

        while not passLengthGuessed:
            Main.Red.passBreaker()
            Main.Blue.CheckGuess()
            time.sleep(0.1)

        print("Red: zakończono symulację.")


Main.run()
