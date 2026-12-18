// ============================================================================
// MOOC2_ROBOT — ESP32-S3 Feetech STS3215 6-Axis Serial Bus Firmware (v1.3.0)
// Bus UART1: TX=GPIO17, RX=GPIO18 @ 1,000,000 bps (FE-URT-1 Half-Duplex Shield)
// USB Serial (115200 bps):
//   J:<j1>,<j2>,<j3>,<j4>,<j5>,<grip_pct>   Move 5 arm joints (deg) + ID6 gripper (0..100%)
//   HOME                                    Return all axes to upright zero pose
//   STATUS                                  Report last commanded joint angles
// ============================================================================

#include <Arduino.h>

#define BUS_TX_PIN 17
#define BUS_RX_PIN 18
#define BUS_BAUD   1000000

static float lastJointsDeg[5] = {0, 0, 0, 0, 0};
static int lastGripPct = 100;

static uint16_t degToStsSteps(float deg) {
  long steps = lroundf(2048.0f + (deg / 360.0f) * 4096.0f);
  if (steps < 0) steps = 0;
  if (steps > 4095) steps = 4095;
  return (uint16_t)steps;
}

static void stsWritePos(uint8_t id, uint16_t pos, uint16_t timeMs, uint16_t speed) {
  uint8_t pkt[13];
  pkt[0] = 0xFF;
  pkt[1] = 0xFF;
  pkt[2] = id;
  pkt[3] = 9;     // length = 7 params + 2
  pkt[4] = 0x03;  // INST_WRITE
  pkt[5] = 0x2A;  // REG_GOAL_POSITION_L
  pkt[6] = (uint8_t)(pos & 0xFF);
  pkt[7] = (uint8_t)((pos >> 8) & 0xFF);
  pkt[8] = (uint8_t)(timeMs & 0xFF);
  pkt[9] = (uint8_t)((timeMs >> 8) & 0xFF);
  pkt[10] = (uint8_t)(speed & 0xFF);
  pkt[11] = (uint8_t)((speed >> 8) & 0xFF);
  uint16_t sum = 0;
  for (int i = 2; i <= 11; ++i) sum += pkt[i];
  pkt[12] = (uint8_t)(~sum & 0xFF);
  Serial1.write(pkt, sizeof(pkt));
}

static void applyAllAxes(const float q[5], int gripPct) {
  for (uint8_t i = 0; i < 5; ++i) {
    lastJointsDeg[i] = constrain(q[i], -170.0f, 170.0f);
    stsWritePos(i + 1, degToStsSteps(lastJointsDeg[i]), 350, 1200);
  }
  lastGripPct = constrain(gripPct, 0, 100);
  float gripDeg = -45.0f + (lastGripPct / 100.0f) * 90.0f;
  stsWritePos(6, degToStsSteps(gripDeg), 250, 1500);
}

void setup() {
  Serial.begin(115200);
  Serial1.begin(BUS_BAUD, SERIAL_8N1, BUS_RX_PIN, BUS_TX_PIN);
  float homeQ[5] = {0, 0, 0, 0, 0};
  applyAllAxes(homeQ, 100);
  Serial.println("READY:MOOC2_STS3215_BUS_V1.3");
}

void loop() {
  if (!Serial.available()) return;
  String line = Serial.readStringUntil('\n');
  line.trim();
  if (line == "HOME") {
    float homeQ[5] = {0, 0, 0, 0, 0};
    applyAllAxes(homeQ, 100);
    Serial.println("OK:HOME");
  } else if (line == "STATUS") {
    Serial.printf("STATUS:%.1f,%.1f,%.1f,%.1f,%.1f,%d\n",
                  lastJointsDeg[0], lastJointsDeg[1], lastJointsDeg[2],
                  lastJointsDeg[3], lastJointsDeg[4], lastGripPct);
  } else if (line.startsWith("J:")) {
    float q[5] = {0, 0, 0, 0, 0};
    int grip = 100;
    String rest = line.substring(2);
    for (int i = 0; i < 6; ++i) {
      int c = rest.indexOf(',');
      String tok = (c >= 0) ? rest.substring(0, c) : rest;
      if (i < 5) q[i] = tok.toFloat();
      else grip = tok.toInt();
      if (c < 0) break;
      rest = rest.substring(c + 1);
    }
    applyAllAxes(q, grip);
    Serial.println("OK:J");
  }
}
