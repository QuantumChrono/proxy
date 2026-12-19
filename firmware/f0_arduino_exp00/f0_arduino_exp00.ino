const int SERVO_PIN = 13;
const int FREQ_HZ = 50;
const int RES_BITS = 14;
const uint32_t MAX_COUNT = (1 << RES_BITS) - 1;
const uint32_t PERIOD_US = 1000000 / FREQ_HZ;
const int P_MIN = 550;
const int P_MAX = 2450;
const int P_STEP = 100;
const int CYCLES = 3;
const int N_POINTS = (P_MAX - P_MIN) / P_STEP + 1;

void set_pulse_us(uint32_t us) {
  if (us < P_MIN) us = P_MIN;
  if (us > P_MAX) us = P_MAX;
  ledcWrite(SERVO_PIN, (us * MAX_COUNT) / PERIOD_US);
}
void wait_for_enter() {
  while (Serial.available()) Serial.read();
  while (!Serial.available()) delay(10);
  delay(50);
  while (Serial.available()) Serial.read();
}
void setup() {
  Serial.begin(115200);
  ledcAttach(SERVO_PIN, FREQ_HZ, RES_BITS);
  set_pulse_us(1500);
  delay(1500);
  Serial.println("Holding 1500 us. Mount plate with 0 under pointer. Press Enter.");
  wait_for_enter();
  Serial.println("Warm-up: one full sweep, no photos");
  for (int p = P_MIN; p <= P_MAX; p += P_STEP) { set_pulse_us(p); delay(300); }
  for (int p = P_MAX; p >= P_MIN; p -= P_STEP) { set_pulse_us(p); delay(300); }
  set_pulse_us(1500);
  Serial.println("Warm-up done. Press Enter for each step.");
  Serial.println("photo_n,cycle,direction,pulse_us");
}
void loop() {
  static bool finished = false;
  if (finished) return;
  int n = 0;
  for (int c = 1; c <= CYCLES; c++) {
    for (int d = 0; d < 2; d++) {
      for (int i = 0; i < N_POINTS; i++) {
        int p = (d == 0) ? P_MIN + i * P_STEP : P_MAX - i * P_STEP;
        wait_for_enter();
        set_pulse_us(p);
        delay(1000);
        n++;
        Serial.print(n);
        Serial.print(",");
        Serial.print(c);
        Serial.print(d == 0 ? ",up," : ",down,");
        Serial.println(p);
      }
    }
  }
  Serial.println("Done");
  set_pulse_us(1500);
  finished = true;
}