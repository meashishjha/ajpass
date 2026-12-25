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

import pytest
from src.ajpass.generate import generate_password


def test_generate_pass():
    password = generate_password(8)
    assert len(password) == 8
    assert any(char.isupper() for char in password)
    assert any(char.islower() for char in password)

