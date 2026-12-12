import subprocess
import util

def main():
    autor = "julianoPinheiro" #input("Digite sua matricula: ")
    inicio = "2026-12-10" #input("Digite a data inicial ex: formato yyyy-MM-dd: ")
    fim = "2026-12-12" #input("Digite a data final ex: formato yyyy-MM-dd: ")

    util.valida_data(inicio)
    util.valida_data(fim)
    
    git_log_criado = [
        "git", "log",
        f"--author={autor}",
        f"--since={inicio}T00:00:00-03:00",
        f"--until={fim}T23:59:59-03:00",
        "--diff-filter=A",
        "--no-merges",
        "--name-status",
        "--pretty=format:>%h %ad %s",
        "--date=format:%F_%H:%M:%S",
        "--abbrev=10",
    ]
    
    git_log_modificado = [
        "git", "log",
        f"--author={autor}",
        f"--since={inicio}T00:00:00-03:00",
        f"--until={fim}T23:59:59-03:00",
        "--diff-filter=M",
        "--no-merges",
        "--name-status",
        "--pretty=format:>%h %ad %s",
        "--date=format:%F_%H:%M:%S",
        "--abbrev=10",
    ]
    
    linhas_logs_criado = subprocess.run(
      git_log_criado,
      capture_output=True,
      text=True
    )
    
    linhas_logs_modificado = subprocess.run(
      git_log_modificado,
      capture_output=True,
      text=True
    )
 
    for linha in linhas_logs_criado.stdout.splitlines():
      print(linha)
      
    print("---------------------------------------------")  
      
    for linha in linhas_logs_modificado.stdout.splitlines():
      print(linha)

main()



