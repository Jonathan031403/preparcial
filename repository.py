from models import pokemon

class pokemonRepository:

    def __init__(self):
        self.pokemons = []
        self.counter = 1

    def create_pokemon(self, name: str, attack: int, live: int, type: str):
        pokemon = pokemon(self.counter, name, attack, live, type)
        self.pokemons.append(pokemon)
        self.counter+=1
        return pokemon

    def get_pokemons(self):
        return self.pokemons

    def get_onepokemon(self):
        return random.choice(self.pokemons)

    def get_onepokemonById(self, pokemon_id: int):
        for pokemon in self.pokemons:
            if pokemon.id == pokemon_id:
                return pokemon
        return None

    def get_pokemonsBattle(self, pokemon_id1: int, pokemon_id2: int):
        pokemon1 = self.get_onepokemonById(pokemon_id1)
        pokemon2 = self.get_onepokemonById(pokemon_id2)

        if pokemon1 is None or pokemon2 is None:
            return "Pokemon no encontrado"

        if (pokemon1.attack + pokemon1.live) > (pokemon2.attack + pokemon2.live):
            return pokemon1
        else:
            return pokemon2
     

    def get_pokemonOrderedBy(self, opcion: str):

        if opcion == "vida":
            return sorted(self.pokemons, key=lambda pokemon: pokemon.live)

        elif opcion == "ataque":
            return sorted(self.pokemons, key=lambda pokemon: pokemon.attack)

        else:
            return self.pokemons