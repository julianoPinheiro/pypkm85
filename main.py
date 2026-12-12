import subprocess
import util
from pathlib import Path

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
    
    print("---------------------SEPADRADO------------------------")
    
    nome_pasta_name_space = Path.cwd().name
    print(nome_pasta_name_space)
 
    hash_comite = ""
    data_comite = ""
    msg_comite = ""
    
    linhas_logs_formatada = []
    
    for linha in linhas_logs_criado.stdout.splitlines():
      if(linha.startswith(">")):
        hash_comite, data_comite, msg_comite = linha.split(" ", 2)
      elif (linha.startswith("A")):
        # parei aqui náo sei como fazer o replace dessa linha  
        prefixo_linha_nome_projeto = linha.replace("A       ",  "")  
        linhas_logs_formatada.append(prefixo_linha_nome_projeto+"#"+hash_comite[1:])
          
    print("total de arquivos: " + str(len(linhas_logs_formatada)))   
       
    for linha in linhas_logs_formatada:
      print(linha)

main()



