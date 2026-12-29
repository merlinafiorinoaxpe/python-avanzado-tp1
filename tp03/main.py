from player import Player, Mp3, Cd, Console, Vinyl

if __name__ == "__main__":
    player = Player()
    print(player.play())

    player.change_source(Cd())
    print(player.play())

    player.change_source(Console())
    print(player.play())

    player.change_source(Vinyl())
    print(player.play())