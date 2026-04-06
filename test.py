from src.custom_exception import CustomException
try:
    print(10/0)
except Exception as e:
    raise CustomException("Something failed", e)