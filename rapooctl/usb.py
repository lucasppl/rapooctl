import usb.core
import usb.util

RAPOO_VENDOR_ID = 0x24AE


class RapooUSB:
    def __init__(self):
        self.device = None
        self.devices = []

    def find(self) -> bool:
        """
        Procura todos os dispositivos Rapoo conectados.
        """

        self.devices = list(
            usb.core.find(
                find_all=True,
                idVendor=RAPOO_VENDOR_ID,
            )
        )

        if not self.devices:
            return False

        # Usa o primeiro encontrado
        self.device = self.devices[0]

        return True

    def list_devices(self):
        """
        Lista todos os dispositivos Rapoo encontrados.
        """

        if not self.devices:
            print("No Rapoo devices found.")
            return

        print("\n=== Rapoo Devices ===\n")

        for i, dev in enumerate(self.devices):

            print(f"[{i}]")

            print(f"Vendor : {hex(dev.idVendor)}")
            print(f"Product: {hex(dev.idProduct)}")

            try:
                print(f"Bus    : {dev.bus}")
            except Exception:
                pass

            try:
                print(f"Address: {dev.address}")
            except Exception:
                pass

            print()

    def open(self):
        """
        Abre o dispositivo USB.
        """

        if self.device is None:
            raise RuntimeError("No device selected.")

        self.device.set_configuration()

    def print_info(self):
        """
        Mostra todas as interfaces e endpoints.
        """

        if self.device is None:
            raise RuntimeError("No device selected.")

        print("\n=== Device Information ===")

        print(f"Vendor : {hex(self.device.idVendor)}")
        print(f"Product: {hex(self.device.idProduct)}")

        for config in self.device:

            print(f"\nConfiguration {config.bConfigurationValue}")

            for interface in config:

                print(
                    f"  Interface {interface.bInterfaceNumber}"
                )

                print(
                    f"    Class    : {hex(interface.bInterfaceClass)}"
                )

                print(
                    f"    SubClass : {hex(interface.bInterfaceSubClass)}"
                )

                print(
                    f"    Protocol : {hex(interface.bInterfaceProtocol)}"
                )

                for endpoint in interface:

                    direction = (
                        "IN"
                        if usb.util.endpoint_direction(
                            endpoint.bEndpointAddress
                        )
                        == usb.util.ENDPOINT_IN
                        else "OUT"
                    )

                    print(
                        f"      Endpoint {hex(endpoint.bEndpointAddress)}"
                        f" ({direction})"
                        f" MaxPacket={endpoint.wMaxPacketSize}"
                    )
