/*Izquierda
1I-PIN 7
2I-PIN 6
3I-PIN 5
6I-PIN 4
7I-PIN 3
8I-PIN 2
Derecha
1D-PIN 8
2D-PIN 9
3D-PIN 10
6D-PIN 11
7D- PIN 12
8D-PIN 13

DO    0x30  0x3C
DO#   0x31  0x3D
RE    0x32  0x3E
RE#   0x33  0x3F
MI    0x34  0x40
FA    0x35  0x41
FA#   0x36  0x42
SOL   0x37  0x43
SOL#  0x38  0x44
LA    0x39  0x45
LA#   0x3A  0x46
SI    0x3B  0x47

*/

const int arraySize = 3;  // We expect 3 bytes at a time
byte midiBytes[arraySize];  // Array to hold 3 bytes

#define NOTES 12

#define UNO 7     //MI
#define DOS 6     //RE
#define TRES 5    //DO
#define CUATRO 8  //DO#
#define CINCO 9   //RE#
#define SEIS 10   //FA
#define SIETE 4   //LA#
#define OCHO 3    //SOL#
#define NUEVE 2   //FA#
#define DIEZ 11   //SOL
#define ONCE 12   //LA
#define DOCE 13   //SI

char pins[NOTES] = {UNO, DOS, TRES, CUATRO, CINCO, SEIS, SIETE, OCHO, NUEVE, DIEZ, ONCE, DOCE};

void setup() {
  Serial.begin(115200);

  for (int i = 0; i < NOTES; i++) {
    pinMode(pins[i], OUTPUT);
    digitalWrite(pins[i], LOW);
  }

}


void loop() {
  if (Serial.available() > 0) {
    // Read 3 bytes from the serial buffer
    int comando = Serial.read();
    if (comando & 0x80 != 0) {
      midiBytes[0] = comando;
      if (Serial.available() > 2) {
        for (int i = 1; i < 3; i++) {
          midiBytes[i] = Serial.read();
        }
      }
      // Process the 3-byte array
      processMidiBytes(midiBytes);
    }
  }
}

void processMidiBytes(byte midiBytes[3]) {
  byte estado = midiBytes[0];  // The first byte is the status byte
  byte byte1  = midiBytes[1];   // The second byte is the first data byte
  byte byte2  = midiBytes[2];   // The third byte is the second data byte

  if (estado == 0x90) {
    int nota = byte1 % 12;
    int vel = (byte2 == 0 ? LOW : HIGH);
    digitalWrite(pins[nota], vel);
  }
  else if (estado == 0x80) {
    int nota = byte1 % 12;
    int vel = LOW;
    digitalWrite(pins[nota], vel);
  }
}
