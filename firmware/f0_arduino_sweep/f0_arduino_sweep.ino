const int SERVO_PIN = 13;
const int FREQ_HZ = 50;
const int RES_BITS = 14;
const uint32_t MAX_COUNT = (1 << RES_BITS) - 1;

void set_pulse_us(uint32_t us) {
  if (us < 550) us = 550;
  if (us > 2450) us = 2450;
  uint32_t duty = (us * MAX_COUNT) / 20000;
  ledcWrite(SERVO_PIN, duty);
}

void setup() {
  Serial.begin(115200);
  ledcAttach(SERVO_PIN, FREQ_HZ, RES_BITS);
  set_pulse_us(1500);
  delay(1000);
}

void loop() {
  for (int us = 1000; us <= 2000; us += 10) { set_pulse_us(us); delay(20); }
  for (int us = 2000; us >= 1000; us -= 10) { set_pulse_us(us); delay(20); }
}