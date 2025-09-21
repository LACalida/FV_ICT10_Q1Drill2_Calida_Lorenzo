from pyscript import document, display

def generate_message(e):
    # get values
    name = document.getElementById("name").value
    age = document.getElementById("age").value
    school = document.getElementById("school").value

    # create multiline string with escape characters
    message = f'''{name}\'s age is currently {age} years old. \n {name} is enrolled at \"{school}.\" This information was gathered through input fields and displayed using a multiline string in Python via PyScript.'''

    # display the message
    display(message, target="output")
