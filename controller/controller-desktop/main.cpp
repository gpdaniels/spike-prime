#include <iostream>
#include <string>
#include <cstring>
#include <unistd.h>
#include <sys/socket.h>
#include <bluetooth/bluetooth.h>
#include <bluetooth/rfcomm.h>

int main(int argc, char* argv[]) {
    if (argc < 2) {
        std::cerr << "Usage: " << argv[0] << " <HUB_BLUETOOTH_MAC_ADDRESS>\n";
        std::cerr << "Example: " << argv[0] << " 38:0B:3C:XX:XX:XX\n";
        return 1;
    }

    const char* dest_addr = argv[1];

    int sock = socket(AF_BLUETOOTH, SOCK_STREAM, BTPROTO_RFCOMM);
    if (sock < 0) {
        perror("Failed to create RFCOMM socket");
        return 1;
    }

    struct sockaddr_rc addr = { 0 };
    addr.rc_family = AF_BLUETOOTH;
    addr.rc_channel = (uint8_t)1;
    str2ba(dest_addr, &addr.rc_bdaddr);

    std::cout << "Connecting to " << dest_addr << "...\n";
    if (connect(sock, (struct sockaddr*)&addr, sizeof(addr)) < 0) {
        perror("Failed to connect to hub");
        close(sock);
        return 1;
    }

    std::cout << "Connected! Reading serial output (Ctrl+C to quit):\n";

    char ch;
    while (true) {
        ssize_t bytes_read = read(sock, &ch, 1);
        if (bytes_read > 0) {
            std::cout << ch << std::flush;
        } else if (bytes_read == 0) {
            std::cout << "\nConnection closed by hub.\n";
            break;
        } else {
            perror("\nRead error");
            break;
        }
    }

    close(sock);
    return 0;
}
