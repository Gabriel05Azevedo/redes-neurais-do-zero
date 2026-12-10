// Carrinho controlado pelo app "Controle Arduino" (curso Redes neurais do zero).
//
// Peças: Arduino Uno ou Nano, módulo Bluetooth HC-05 ou HC-06, ponte H L298N
// (ou L9110S), dois motores DC com rodas, suporte de pilhas (6 a 9 V), LED e buzzer.
//
// Ligações
//   HC-05 TX  -> pino 10 (RX do SoftwareSerial)
//   HC-05 RX  <- pino 11 por um divisor de tensão (1 kΩ + 2 kΩ): o HC-05 usa 3,3 V
//   HC-05 VCC -> 5V    HC-05 GND -> GND
//   L298N ENA -> 5 (PWM)  IN1 -> 7  IN2 -> 8     motor esquerdo
//   L298N ENB -> 6 (PWM)  IN3 -> 9  IN4 -> 12    motor direito
//   LED (com resistor de 220 Ω) -> 13   buzzer -> A0
//   GND do Arduino ligado ao GND da ponte H e das pilhas
//
// Protocolo: um caractere por comando
//   F frente  B ré  L esquerda  R direita  S parar
//   G frente-esq.  I frente-dir.  H ré-esq.  J ré-dir.
//   0..9 velocidade   W/w luz   V/v buzina
//
// Segurança: se nenhum comando chegar em 500 ms, o carrinho para sozinho.
// O app repete o comando a cada 150 ms enquanto o botão fica apertado.

#include <SoftwareSerial.h>

SoftwareSerial bt(10, 11);  // RX, TX

const byte ENA = 5, IN1 = 7, IN2 = 8;
const byte ENB = 6, IN3 = 9, IN4 = 12;
const byte LUZ = 13, BUZINA = A0;
const unsigned long LIMITE_MS = 500;

int velocidade = 200;            // 0 a 255 (PWM)
unsigned long ultimoComando = 0;
bool andando = false;

// esquerda e direita vão de -1 (ré) a 1 (frente); 0.5 = meia força
void motores(float esquerda, float direita) {
  digitalWrite(IN1, esquerda > 0);
  digitalWrite(IN2, esquerda < 0);
  digitalWrite(IN3, direita > 0);
  digitalWrite(IN4, direita < 0);
  analogWrite(ENA, abs(esquerda) * velocidade);
  analogWrite(ENB, abs(direita) * velocidade);
  andando = esquerda != 0 || direita != 0;
}

void executar(char c) {
  switch (c) {
    case 'F': motores( 1,    1);    break;
    case 'B': motores(-1,   -1);    break;
    case 'L': motores(-1,    1);    break;   // gira no lugar
    case 'R': motores( 1,   -1);    break;
    case 'G': motores( 0.4,  1);    break;   // curva aberta
    case 'I': motores( 1,    0.4);  break;
    case 'H': motores(-0.4, -1);    break;
    case 'J': motores(-1,   -0.4);  break;
    case 'S': motores( 0,    0);    break;
    case 'W': digitalWrite(LUZ, HIGH); break;
    case 'w': digitalWrite(LUZ, LOW);  break;
    case 'V': tone(BUZINA, 880);       break;
    case 'v': noTone(BUZINA);          break;
    default:
      if (c >= '0' && c <= '9') velocidade = map(c - '0', 0, 9, 0, 255);
      return;  // velocidade não renova o tempo limite
  }
  ultimoComando = millis();
}

void setup() {
  pinMode(ENA, OUTPUT); pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(ENB, OUTPUT); pinMode(IN3, OUTPUT); pinMode(IN4, OUTPUT);
  pinMode(LUZ, OUTPUT);
  Serial.begin(9600);  // monitor serial do computador, para ver os comandos
  bt.begin(9600);      // velocidade de fábrica do HC-05 e do HC-06
  motores(0, 0);
  Serial.println("Pronto. Conecte pelo app.");
}

void loop() {
  while (bt.available()) {
    char c = bt.read();
    Serial.print(c);
    executar(c);
  }
  // também aceita comandos digitados no monitor serial, para testar sem celular
  while (Serial.available()) executar(Serial.read());

  if (andando && millis() - ultimoComando > LIMITE_MS) {
    motores(0, 0);  // o sinal sumiu: para
    Serial.println(" [parou: sem comandos]");
  }
}
