import os, sys
from src.logger import logging

# a, b, c = 1,2,3

# _, _, 3 --> HERE WE SHOULD ONLY C'S VALUE AND SHOULDN'T A AND B SO, WE CAN WRITE LIKE THIS


def error_message_detailed(error, error_detailed:sys):
    _, _, exc_tb = error_detailed.exc_info() # Here exc_tb means [EXECUTION STARTS FROM FIRST TRY-BLOCK LINE] {exc_info --> THE INFORMATION OF EXECUTION}

    file_name = exc_tb.tb_frame.f_code.co_filename # [HRE tb_frame --> reads line by line try exception block, f_code --> from where exception is occured, co_filename --> It goes all the directories like: components and pipeline and run all the try except block]


    error_message = "Error occured in python script name [{0}] line number [{1}] error message [{2}]".format(
        file_name,exc_tb.tb_lineno, str(error)
    )

    return error_message

# Custom Classes

class CustomException(Exception):
    def __init__(self, error_message, error_detailed:sys):
        super().__init__(error_message)
        self.error_message = error_message_detailed(error_message, error_detailed=error_detailed)

    def __str__(self):
        return self.error_message
    

if __name__ == "__main__":
    try: 
        a = 1/0
    
    except Exception as e:
        logging.info("Division by zero")
        raise CustomException(e,sys)