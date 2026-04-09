import csv

linhas_saida = []

with open("csv_to_md/arquivo.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    print(reader.fieldnames)

with open("csv_to_md/arquivo.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        linha = f'Title:{row["Title"]} --> Image Description:{row["Image Description"]}'
        linhas_saida.append(linha)
    with open("csv_to_md/saida.md", "w", encoding="utf-8") as f:
        f.write("\n".join(linhas_saida))

print("Arquivo salvo com sucesso em csv_to_md/saida.md")