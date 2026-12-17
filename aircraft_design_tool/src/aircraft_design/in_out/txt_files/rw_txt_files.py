
import json

def read_json_file(file_path):
    """
    Read a JSON file and return its contents as a dictionary.

    Parameters:
    - file_path: Path to the input JSON file.

    Returns:
    - Dictionary containing the data from the JSON file.
    """
    with open(file_path, 'r') as json_file:
        data = json.load(json_file)
    return data




def write_json_file(input_dict, file_path):
    """
    Write the input dictionary to a JSON file.

    Parameters:
    - input_dict: Dictionary containing input data.
    - file_path: Path to the output JSON file.
    """    

    with open(file_path, 'w') as json_file:
        json.dump(input_dict, json_file, indent=4, sort_keys=True)


