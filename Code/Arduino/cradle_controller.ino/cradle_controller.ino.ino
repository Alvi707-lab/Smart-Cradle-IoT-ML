/*
 cradle_controller.ino
 Demonstration sketch: receive serial commands to rock cradle motor.
*/

int motorPin = 9; // PWM pin to motor driver

void setup() {
  pinMode(motorPin, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  if (Serial.available() > 0) {
    char command = Serial.read();
    if (command == 'R') {       // 'R' => Rock for 2 seconds
      analogWrite(motorPin, 200); // PWM speed (0-255)
      delay(2000);
      analogWrite(motorPin, 0);
    } else if (command == 'S') { // 'S' => Stop
      analogWrite(motorPin, 0);
    }
  }
}
