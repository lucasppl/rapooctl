from rapooctl.usb import RapooUSB

mouse = RapooUSB()

print("Searching Rapoo devices...")

if not mouse.find():
    print("No Rapoo devices found.")
    exit(1)

mouse.list_devices()

try:
    mouse.open()
    print("\nSuccessfully opened device!\n")
except Exception as e:
    print("\nCould not open device:")
    print(e)

mouse.print_info()
