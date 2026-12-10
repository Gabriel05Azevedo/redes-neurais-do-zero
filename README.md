# Redes neurais do zero

Curso livre, gratuito e on-line de introdução a redes neurais, em português, oferecido pela UEMS (Brasil) em colaboração com a UNC-FaMAF (Argentina).

**Acesse o curso:** https://gabriel05azevedo.github.io/redes-neurais-do-zero/

**Idiomas:** português (`index.html`), inglês (`en.html`) e espanhol (`es.html`), com o seletor PT / EN / ES no topo de cada página. Ao mudar o texto de uma aula, atualize as três versões.

**Inscrição (opcional):** https://docs.google.com/forms/d/e/1FAIpQLSdGy6yPDuEg5duuKtxBA2bmqcwT4nEMwLwmhj5p3NFQY7_6SQ/viewform

## Aulas

1. O que é aprender com dados
2. O neurônio artificial
3. Camadas e probabilidades
4. Como a rede aprende
5. Treino, teste e o que medir
6. Imagens e convolução
7. Redes pequenas em aparelhos pequenos
8. Fala e texto viram números
9. Comparar cada pessoa com ela mesma
10. Privacidade, ética e limites
11. Portas lógicas com neurônios
12. Laboratório: câmera e microfone

### Módulo extra: robótica e aplicativos

- **R1.** Arduino: entradas, saídas e PWM
- **R2.** Motores, ponte H e um robô de duas rodas
- **R3.** Sensores e um neurônio que dirige (veículos de Braitenberg)
- **A1.** Como um aplicativo conversa com o robô
- **A2.** Controle remoto para Arduino, com o aplicativo para baixar

O aplicativo Android de controle remoto está em [`app/controle-remoto-arduino.apk`](app/controle-remoto-arduino.apk), e o código dele em [`app/controle_remoto`](app/controle_remoto). O sketch do carrinho que ele controla está em [`robotica/carrinho_bluetooth`](robotica/carrinho_bluetooth).

Cada aula tem uma figura interativa, explicação com exemplos calculados e figuras ao longo do texto, um código curto em Python explicado linha a linha, uma atividade "Mão na massa" e referências de artigos.

As figuras da pasta `img/` são geradas por `gerar_figuras.py` (`python gerar_figuras.py`).

## Atividades no seu computador

A pasta [`atividades`](atividades) tem programas curtos que usam a câmera e o microfone:

| Arquivo | O que faz |
|---|---|
| `portas_logicas.py` | Um neurônio aprende E, OU e NÃO-E, e falha no XOU |
| `xor_duas_camadas.py` | XOU com camada escondida e retropropagação em NumPy |
| `camera_filtros.py` | Filtros de convolução ao vivo na câmera |
| `camera_ensinar.py` | Ensine a câmera a separar duas coisas |
| `microfone_volume.py` | Volume e frequências do microfone no terminal |
| `microfone_ensinar.py` | Grave dois sons e teste o reconhecimento |

```bash
cd atividades
pip install -r requirements.txt
python portas_logicas.py
```

Nada é gravado nem enviado: imagens e sons são analisados na memória e descartados.

## Exemplos para estudar

A pasta [`exemplos`](exemplos) tem 15 programas curtos e independentes, um conceito por arquivo (regressão, softmax, convolução, sobreajuste, métricas, k-médias, autograd, quantização...). Só precisam de NumPy e usam dados gerados no próprio código.

## Licença

Texto e figuras sob [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pt_BR): use e adapte citando o curso. Os códigos podem ser usados livremente.
