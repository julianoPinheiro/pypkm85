from datetime import datetime

def valida_data(data):


    try:
      datetime.strptime(data, "%Y-%m-%d")
      return True
    except ValueError:
      print("data invalida: " + data)
      return False