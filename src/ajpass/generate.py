# (C) Copyright 2026 by Ashish Jha and Outshine Labs.                       #
# All Rights Reserved.  https://wwww.ashishjha.com/                         #
# Copyright.  https://wwww.outshinelabs.com/                                #
#                                                                           #
# DISCLAIMER: The authors and publisher of this book/code have used their   #
# best efforts in preparing the book/code. These efforts include the        #
# development, research, and testing of the theories and programs           #
# to determine their effectiveness. The authors and publisher make          #
# no warranty of any kind, expressed or implied, with regard to these       #
# programs or to the documentation contained in these books/codes.          #
# The authors and publisher shall not be liable in any event for incidental #
# or consequential damages in connection with, or arising out of, the       #
# furnishing, performance, or use of these programs.                        #

import secrets
import string

def generate_password(length: int = 6) -> str:
    """
    A generator that creates a password of at least 6 characters and contains
    at least one uppercase & lowercase letter, 1 number and at 1 symbol

    """
    assert length >= 6, f"Password length can't be less than 6, {length} given!"
    while True:
        pwd = ""
        for i in range(length):
            pwd += "".join(
                secrets.choice(
                    string.ascii_letters + string.digits + string.punctuation
                )
            )
        if (
            (any(char.isupper() for char in pwd))
            and (any(char.islower() for char in pwd))
            and (any(char in string.punctuation for char in pwd))
            and (any(char in string.digits for char in pwd))
        ):
            break

    return pwd