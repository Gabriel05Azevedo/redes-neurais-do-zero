# Exemplos simples para estudar

Programas curtos e independentes, um conceito por arquivo. Todos usam dados gerados no próprio código (nada para baixar), só precisam de **NumPy** e rodam em segundos. Dois deles salvam uma figura se o matplotlib estiver instalado.

```bash
pip install numpy matplotlib
python 01_regressao_linear.py
```

| Arquivo | O que mostra | Aula |
|---|---|---|
| `01_regressao_linear.py` | Descida do gradiente ajustando uma reta | 4 |
| `02_regressao_logistica.py` | Um neurônio com sigmoide separando duas classes | 2 |
| `03_rede_duas_luas.py` | Camada escondida e retropropagação aprendendo uma fronteira curva | 3, 4 |
| `04_softmax_tres_classes.py` | Softmax e entropia cruzada com três classes | 3 |
| `05_digitos_5x5.py` | Rede reconhecendo dígitos desenhados numa grade 5 × 5 | 3, 5 |
| `06_convolucao_manual.py` | Convolução e max pooling escritos à mão | 6 |
| `07_sobreajuste.py` | Erro no treino × erro em dados novos conforme o modelo cresce | 5 |
| `08_metricas.py` | Matriz de confusão, precisão, cobertura, F1 e curva ROC | 10 |
| `09_kmeans.py` | Agrupamento sem rótulos (k-médias) | 9 |
| `10_knn.py` | K vizinhos mais próximos e por que padronizar | 2 |
| `11_sentimento_texto.py` | Saco de palavras e um neurônio classificando frases | 8 |
| `12_autograd_minimo.py` | Derivadas automáticas em 40 linhas, como no PyTorch | 4 |
| `13_serie_temporal.py` | Prever o próximo valor com janelas, comparando com um palpite simples | 7 |
| `14_quantizacao.py` | Guardar pesos em 8, 4 e 2 bits e medir a perda | 7 |
| `15_gradiente_que_some.py` | Por que redes fundas com sigmoide treinam mal | 3, 4 |

Cada arquivo termina com uma sugestão do tipo **"Experimente:"**. Mude um número, rode de novo e veja o que acontece: é a melhor forma de entender o código.
