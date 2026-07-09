import usb.core

print("Searching USB devices...\n")

for dev in usb.core.find(find_all=True):

    if dev.idVendor == 0x24AE:

        print("----------------------")
        print(f"Vendor : {hex(dev.idVendor)}")
        print(f"Product: {hex(dev.idProduct)}")

        try:
            print("Manufacturer:", dev.manufacturer)
        except:
            pass

        try:
            print("Product:", dev.product)
        except:
            pass
