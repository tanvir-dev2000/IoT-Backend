import logging
import json
import time
from tuya_iot import TuyaOpenAPI, TuyaOpenMQ, TUYA_LOGGER

# --- Import credentials from your env file ---
# We are importing ACCESS_KEY as it's defined in your env.py
from env import ENDPOINT, ACCESS_ID, ACCESS_KEY, DEVICE_ID, USERNAME, PASSWORD  # <--- Importing ACCESS_KEY here

# --- IMPORTANT: Map ACCESS_KEY to ACCESS_SECRET ---
# Your env.py has the Client Secret value assigned to ACCESS_KEY.
# The TuyaOpenAPI constructor expects the Client Secret as its third argument.
CLIENT_SECRET_FOR_TUYA_API = ACCESS_KEY  # <--- We are using ACCESS_KEY's value as the actual Client Secret

# --- Configure logging for Tuya SDK messages (very helpful for debugging MQTT) ---
TUYA_LOGGER.setLevel(logging.DEBUG)  # Set to DEBUG to see all MQTT related logs

# --- DP Definitions from your API Response (MUST BE INCLUDED IN YOUR SCRIPT) ---
# This dictionary contains the precise 'code', 'name', 'type', and 'scale' (if applicable)
DP_SPECS = {
    "total_forward_energy": {"name": "正向总有功电量 (Total Forward Energy)", "type": "Integer", "scale": 100,
                             "unit": "kWh"},
    "phase_a": {"name": "A相电压，电流及功率 (Phase A V/C/P)", "type": "Raw",
                "description": "Packed hex data, requires specific parsing docs."},
    "fault": {"name": "故障告警 (Fault Alarm)", "type": "Bitmap",
              "labels": ["short_circuit_alarm", "surge_alarm", "overload_alarm", "leakagecurr_alarm", "temp_dif_fault",
                         "fire_alarm", "high_power_alarm", "self_test_alarm", "ov_cr", "unbalance_alarm", "ov_vol",
                         "undervoltage_alarm", "miss_phase_alarm", "outage_alarm", "magnetism_alarm", "credit_alarm",
                         "no_balance_alarm"]},
    "switch_prepayment": {"name": "预付费功能开关 (Prepayment Switch)", "type": "Boolean"},
    "clear_energy": {"name": "剩余可用电量清零 (Clear Remaining Energy)", "type": "Boolean"},
    "balance_energy": {"name": "剩余可用电量显示 (Remaining Balance Energy)", "type": "Integer", "scale": 1,
                       "unit": "kWh"},
    "charge_energy": {"name": "电量充值 (Charge Energy)", "type": "Integer", "scale": 1, "unit": "kWh"},
    "leakage_current": {"name": "剩余电流显示 (Leakage Current)", "type": "Integer", "scale": 1, "unit": "mA"},
    "switch": {"name": "断路器开关 (Breaker Switch)", "type": "Boolean"},
    "alarm_set_1": {"name": "告警设置1 (Alarm Setting 1)", "type": "Raw"},
    "alarm_set_2": {"name": "告警设置2 (Alarm Setting 2)", "type": "Raw"},
    "breaker_id": {"name": "设备号显示 (Device Breaker ID)", "type": "String"},
    "leakagecurr_test": {"name": "剩余电流测试 (Leakage Current Test)", "type": "Boolean"},
    "power_factor": {"name": "功率因素 (Power Factor)", "type": "Integer", "scale": 1000},
    "supply_frequency": {"name": "供电频率 (Supply Frequency)", "type": "Integer", "scale": 10, "unit": "Hz"},
    "output_voltage": {"name": "Voltage", "type": "Integer", "scale": 10, "unit": "V"},
    "output_current": {"name": "Current", "type": "Integer", "scale": 1000, "unit": "A"},
    "output_power": {"name": "有功功率 (Active Power)", "type": "Integer", "scale": 1000, "unit": "kW"},
    "refresh": {"name": "刷新上报 (Refresh Report)", "type": "Boolean"},
    "clr_all_energy": {"name": "清电量 (Clear All Energy)", "type": "Boolean"}
}


# --- Function to interpret Bitmap fault codes (MUST BE INCLUDED IN YOUR SCRIPT) ---
def interpret_fault_bitmap(value, labels):
    if not isinstance(value, int):
        return f"Unknown fault value type: {value}"

    active_alarms = []
    for i, label in enumerate(labels):
        if (value >> i) & 1:  # Check if the i-th bit is set
            active_alarms.append(label)

    if not active_alarms:
        return "No active faults"
    return ", ".join(active_alarms)


# --- The entire on_message function ---
def on_message(msg):
    try:
        # 'msg' is already a Python dictionary from TuyaOpenMQ, no need to decode or loads.
        message_data = msg

        # Check if the message contains the 'data' and 'status' fields we expect for DP updates
        if 'data' in message_data and 'status' in message_data['data']:
            dev_id = message_data['data'].get('devId')
            status_list = message_data['data'].get('status', [])

            # Print a more accurate message type, perhaps based on 'protocol' or just a generic "Device Data Update"
            print(f"\n--- Received MQTT Device Data Update (Protocol: {message_data.get('protocol')}) ---")

            # You can uncomment the line below if you want to see the full raw data for debugging purposes
            # print(json.dumps(message_data, indent=2))

            # Optionally, filter for your specific device if you only want its updates
            # if dev_id == DEVICE_ID: # Uncomment and ensure DEVICE_ID is defined globally
            print(f"Device ID: {dev_id} - DP Status Update:")
            for dp_change in status_list:
                # The dp_change dict contains 'code' and 'value'
                dp_code = dp_change.get('code')
                dp_value = dp_change.get('value')

                dp_info = DP_SPECS.get(dp_code)  # Use the code to lookup in DP_SPECS

                if dp_info:
                    dp_name = dp_info["name"]
                    dp_type = dp_info["type"]
                    dp_scale = dp_info.get("scale", 1)
                    dp_unit = dp_info.get("unit", "")

                    display_value = dp_value
                    if dp_type == "Integer":
                        display_value = dp_value / dp_scale
                        # Add specific formatting based on unit or common knowledge if needed
                        if dp_code in ["total_forward_energy", "balance_energy", "charge_energy", "power_factor",
                                       "output_current", "output_power"]:
                            print(f"  {dp_name} ({dp_code}): {display_value:.3f} {dp_unit}")
                        elif dp_code in ["supply_frequency"]:
                            print(f"  {dp_name} ({dp_code}): {display_value:.2f} {dp_unit}")
                        elif dp_code in ["output_voltage"]:
                            print(f"  {dp_name} ({dp_code}): {display_value:.1f} {dp_unit}")
                        else:
                            print(f"  {dp_name} ({dp_code}): {display_value} {dp_unit}")
                    elif dp_type == "Boolean":
                        print(f"  {dp_name} ({dp_code}): {'ON' if dp_value else 'OFF'}")
                    elif dp_type == "Bitmap":
                        labels = dp_info.get("labels", [])
                        interpreted_faults = interpret_fault_bitmap(dp_value, labels)
                        print(f"  {dp_name} ({dp_code}): {interpreted_faults} (Raw: {dp_value})")
                    elif dp_type == "Raw":
                        print(f"  {dp_name} ({dp_code}): {dp_value} (Raw Data - needs specific parsing)")
                    else:  # String, Enum, etc.
                        print(f"  {dp_name} ({dp_code}): {display_value}")
                else:
                    print(f"  Unknown DP Code: {dp_code} -> Value: {dp_value}")
            # else: # If you had a device ID filter uncommented above, uncomment this
            #     print(f"  Update for a different device: {dev_id}")
        else:
            # This block will catch any MQTT messages that don't fit the expected device data structure
            print(f"\n--- Received Other MQTT Message (Protocol: {message_data.get('protocol', 'N/A')}) ---")
            print(json.dumps(message_data, indent=2))  # Print the full message content for debugging these other types

    except Exception as e:
        print(f"An error occurred in on_message: {e} - Message: {msg}")


# --- Main execution block ---
if __name__ == "__main__":
    # --- Initialize TuyaOpenAPI (for authentication) ---
    # This now correctly passes your Client ID (ACCESS_ID) and Client Secret (CLIENT_SECRET_FOR_TUYA_API)
    openapi = TuyaOpenAPI(ENDPOINT, ACCESS_ID, CLIENT_SECRET_FOR_TUYA_API)  # <--- Corrected initialization

    print("Attempting to connect to Tuya Cloud API for MQTT setup...")
    connect_response = openapi.connect(USERNAME, PASSWORD, "eu", "tuyasmart")
    print(f"Connect response: {connect_response}")

    if connect_response and connect_response.get("success"):
        print("Successfully connected to Tuya Cloud API. Starting MQTT listener...")

        openmq = TuyaOpenMQ(openapi)
        openmq.add_message_listener(on_message)
        openmq.start()

        print(f"Listening for real-time updates for device: {DEVICE_ID}...")
        print("Press Ctrl+C to stop.")

        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\nStopping MQTT listener...")
            openmq.stop()
            print("Script finished.")

    else:
        print("Failed to establish connection to Tuya Cloud API. Cannot start MQTT listener.")
        print("Please review the 'Connect response' above for details. Resolve the 501 error first.")