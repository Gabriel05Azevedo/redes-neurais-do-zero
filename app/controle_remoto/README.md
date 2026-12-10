# Controle Arduino (app Android)

Controle remoto por Bluetooth clássico (módulo HC-05/HC-06 ou ESP32) para o carrinho de
[`robotica/carrinho_bluetooth`](../../robotica/carrinho_bluetooth). Uma tela, um arquivo Java, sem bibliotecas.

## Protocolo

Um caractere por comando:

| Letra | Ação | Letra | Ação |
|---|---|---|---|
| `F` | frente | `G` | frente e esquerda |
| `B` | ré | `I` | frente e direita |
| `L` | esquerda | `H` | ré e esquerda |
| `R` | direita | `J` | ré e direita |
| `S` | parar | `0`–`9` | velocidade |
| `W` / `w` | luz liga/desliga | `V` / `v` | buzina liga/desliga |

Enquanto um botão de direção fica apertado, o app repete o comando a cada 150 ms; o sketch para
o carrinho se ficar 500 ms sem receber nada.

## Compilar

Só com o Android SDK (sem Gradle): JDK 17+, `build-tools;35.0.0` e `platforms;android-35`.

```bash
ANDROID_HOME=~/Android/Sdk ./compilar.sh
```

O APK sai em `../controle-remoto-arduino.apk`. Na primeira vez, o script cria a chave de
assinatura `assinatura.jks` (fora do Git). **Guarde uma cópia dela:** sem a mesma chave, uma nova
versão do app não instala por cima da antiga.
