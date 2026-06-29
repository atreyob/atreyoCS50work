import json

import requests



def get_pokemon_name(name):
    name = name.lower().strip()
    return name
def get_url(name):
    base_url = "https://pokeapi.co/api/v2/pokemon/"
    url = base_url + name
    return url
# return list of pokemon

def get_data(url):
    try:
        response = requests.get(url)
        # in PYTHON try except only for Python exceptions
    except requests.RequestException:
        # This catches actual internet connection dropouts
        print("Could not connect to the server.")
        return None

    # Now use a standard IF statement to check the HTTP status code
    if response.status_code == 404:
        print("Pokemon not found")
        raise ValueError
    data = response.json()
    json_data = json.dumps(data, indent=4)

    # Write the string to a new file
    with open("output_data.json", "w") as file:
        file.write(json_data)

    return data

def parse_data(data):
    # Create an empty list to store the clean strings
    pokemon_types = []
      #  print("Pokemon name: " + f"{data['name']}")

  #  print("Pokemon ID: "+ f"{data['id']}" )
   # print("Pokemon height: "+ f"{data['height']}")
  #  print("Pokemon weight: "+ f"{data['weight']} ")
    pokemon_dict = {
        "name": data["name"].capitalize(),
        "id": data["id"],
        "height": data["height"],
        "weight": data["weight"],
        "type": [],
        "stat_name": [],
        "stat_value": []
    }

    # better we change this to list

    for item in data["types"]:
        type_name = item["type"]["name"] #what does this mean
        pokemon_dict["type"].append(type_name)
        # go through python lists, dicitionarys , how to access them , search them, and add them

    for item in data["stats"]:
        stat_name = item["stat"]["name"]
        stat_value = item["base_stat"]
        pokemon_dict["stat_name"].append(stat_name)
        pokemon_dict["stat_value"].append(stat_value)
    #    print(pokemon_types)
   # print(pokemon_dict)
    print_pokedex_card(pokemon_dict)
def main():
    while True:
            #we shld fdo range validation of the pokedex API
            try:
                user_input = input("Please enter your choice ( enter POKEDEX ID or name): ")
                # i want the user to be prompted to type input again once he/she types the first input and he gets the pokemon info
            # Later on could check input vs a list of known pokemon nmames
                name = get_pokemon_name(user_input)
            # get a nameslist, split by common delimiter
                url = get_url(name)
            # do a get urls
                data = get_data(url)
                parse_data(data)
            except KeyboardInterrupt:
                print("\n\nClosing Pokedex archive. Active logs saved.")
                break


def build_stat_bar(value, max_value=150, total_length=100):
    """
    Generates a text-based progress bar string based on a stat value.
    """
    # 1. Calculate how many segments should be filled
    # min() acts as a safety guard so a huge stat doesn't stretch your bar past total_length
    filled_slots = min(round((value / max_value) * total_length), total_length)

    # 2. The rest of the bar length gets filled with empty tracker slots
    empty_slots = total_length - filled_slots

    # 3. Use string multiplication to repeat the characters and join them
    return "█" * filled_slots + "░" * empty_slots


def print_pokedex_card(pokemon_dict):
    # later on we shlould try to colroize this
    """
    Accepts a parsed pokemon dictionary and prints a beautiful terminal UI card.
    """
    print("\n" + "=" * 40)
    print(f" POKEDEX ENTRY #{pokemon_dict['id']:03}")
    print(f" NAME: {pokemon_dict['name']}")
    print(f" TYPE(S): {', '.join(pokemon_dict['type'])}") # what does this '.join(function do)
    print(f" DIMENSIONS: Height: {pokemon_dict['height']} | Weight: {pokemon_dict['weight']}")
    print("-" * 40)
    print(" BASE STATS:")

    # zip() pairs up item 0 from names with item 0 from values, then item 1, etc.
    for name, value in zip(pokemon_dict["stat_name"], pokemon_dict["stat_value"]):
        # Call your custom progress bar generator
        # Adjusting total_length to 20 here so it fits beautifully in the terminal
        bar = build_stat_bar(value, max_value=150, total_length=20)

        # :<15 left-aligns the stat name in a 15-character block
        # :>3 right-aligns the number so 2-digit and 3-digit stats stay aligned
        print(f"  {name:<15} | {value:>3} | {bar}")

    print("=" * 50 + "\n")
main()
def trial():
    try:
        user_input = input("Please enter your choice (POKEDEX ID or name): ")

        # Process input and fetch data
        name = get_pokemon_name(user_input)
        url = get_url(name)
        data = get_data(url)

        # If get_data returned valid data, parse and display it
        if data:
            pokemon_profile = parse_data(data)

            # Store this profile into your history list
            ##          pokedex_history.append(pokemon_profile)

            # Call your display logic to print it out beautifully
            print_pokedex_card(pokemon_profile)

    except KeyboardInterrupt:
        # This cleanly catches Ctrl+C and lets the program end gracefully
        print("\n\nClosing Pokedex archive. Active logs saved.")
        ##    print(f"Total Pokemon cataloged this session: {len(pokedex_history)}")
  ##      break
