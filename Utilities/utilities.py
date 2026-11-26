import os

<<<<<<< HEAD
START_SEQUENCE = "\033[90m"  # ANSI escape code for gray text
END_SEQUENCE = "\033[0m"  # ANSI escape code to reset text color
=======
START_SEQUENCE = "\033[90m" # ANSI escape code for gray text 
END_SEQUENCE = "\033[0m]" # ANSI escape code to reset text color 
>>>>>>> 1fccc0517d6a2ea73e93cbe41e86caecf6b65151


def log(text):
    if os.getenv("DEBUG") == "True":
<<<<<<< HEAD
        print(f"  {START_SEQUENCE}{text}{END_SEQUENCE}")
=======
        print(f" {START_SEQUENCE}{text}{END_SEQUENCE}")
>>>>>>> 1fccc0517d6a2ea73e93cbe41e86caecf6b65151
