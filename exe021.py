from pygame import mixer
mixer.init()
mixer.music.load("eye.mp3")
mixer.music.play()

x = input("Digite algo para parar: ")