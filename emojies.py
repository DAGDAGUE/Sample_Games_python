import emoji

def emojeis_converts(message) :
    words = message.split()
    emojeis = {
        "/":emoji.emojize(":white_heart:"),
        "!":emoji.emojize(":thumbs_up:"),
        ";":emoji.emojize(":black_heart:")
    }
    outpout = ""
    for word in words :
        outpout += emojeis.get(word , word) + " "
    return outpout

message = input('> ')
print(emojeis_converts(message))