meme_dict = {
    "XD": "Carita riéndose con los ojos cerrados",
    "OMG": "¡Dios mío!”, sorpresa o asombro",
    "IDK": "No sé",
    "BRB": "Vuelvo enseguida",
    "AFK": "Lejos del teclado”, usado en juegos para decir que no estás activo",
    "GG": "Buen juego, se usa al terminar una partida",
    "LOL": "Reírse fuerte, usado para algo gracioso",
}
while (True) :
    
    word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
    if word in meme_dict.keys():
        print(meme_dict[word])
    else:
        print("La palabra que ingresaste no existe")
