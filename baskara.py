import pandas as pd

dados = {
    'Nome': ['Ana', 'Bruno', 'Carla', 'Diego', 'Eva'],
    'Nota': [7.5, 9.0, 6.0, 8.5, 5.5],
    'Turma': ['Turma A', 'Turma A', 'Turma A','Turma B', 'Turma C']
}

df = pd.DataFrame(dados)

media = df['Nota'].mean()
print(f"Média das notas: {media}")

acima_media = df[df['Nota'] > media]

print("\nAlunos com nota acima da média:")
print(acima_media)