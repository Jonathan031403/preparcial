from fastapi import FastAPI, HTTPException
from repository import pokemonRepository

app = FastAPI()

repo = pokemonRepository()


@app.get("/showallpokemons")
def get_pokemons():
    pokemons = repo.get_pokemons()
    return [pokemon.to_dict() for pokemon in pokemons]

@app.get("/showonepokemon")
def get_pokemon():
    pokemon = repo.get_onepokemon()
    return pokemon.to_dict()


@app.get("/showonepokemonbyId/{pokemon_id}")
def get_pokemonbyId(pokemon_id: int):
    pokemon = repo.get_onepokemonById(pokemon_id)

    if not pokemon:
        raise HTTPException(status_code=404, detail="pokemon not found")

    return pokemon.to_dict()

@app.get("/pokemonbattle/{pokemon1_id}/{pokemon2_id}")
def get_pokemonsBattle(pokemon1_id: int, pokemon2_id: int):
    ganador = repo.get_pokemonsBattle(pokemon1_id, pokemon2_id)

    return ganador.to_dict()

@app.get("/pokemonordereby/{opcion}")
def get_pokemonOrderedBy(opcion: str):
    ordered = repo.get_pokemonOrderedBy(opcion)
    