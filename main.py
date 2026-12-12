import subprocess
import util

# git log --author="$autor" --since=$inicio"T00:00:00-03:00" --until=$fim"T23:59:59-03:00" --no-merges --name-status --pretty="format:>%h %ad %s" --date=format:"%F_%H:%M:%S" --abbrev=10 >$gitLogOutPutFile

""""
resultado = subprocess.run(
    ["git", "log", "--oneline"],
    capture_output=True,
    text=True
)

for linha in resultado.stdout.splitlines():
    print(linha)

"""
def main():
    autor = input("Digite sua matricula: ")
    inicio = input("Digite a data inicial ex: formato yyyy-MM-dd: ")
    fim = input("Digite a data final ex: formato yyyy-MM-dd: ")

    util.valida_data(inicio)
    util.valida_data(fim)
    
    git_log_args = [
        "git", "log",
        f"--author={autor}",
        f"--since={inicio}T00:00:00-03:00",
        f"--until={fim}T23:59:59-03:00",
        "--no-merges",
        "--name-status",
        "--pretty=format:>%h %ad %s",
        "--date=format:%F_%H:%M:%S",
        "--abbrev=10",
    ]
    
    linhas_logs = subprocess.run(
      git_log_args,
      capture_output=True,
      text=True
    )
 
    for linha in linhas_logs.stdout.splitlines():
      print(linha)

main()



