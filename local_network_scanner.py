import argparse
import errno
import socket
from typing import NamedTuple


TARGET_IP = "127.0.0.1"
COMMON_PORTS = (21, 22, 23, 25, 53, 80, 110, 139, 143, 443, 445, 3306, 5432, 6379, 8000, 8080, 8443)


class PortResult(NamedTuple):
    port: int
    state: str


def scan_localhost(ports=COMMON_PORTS, timeout=0.3, socket_factory=socket.socket):
    """Verifica portas TCP comuns somente no loopback IPv4 deste computador."""
    if isinstance(timeout, bool) or not isinstance(timeout, (int, float)) or not 0 < timeout <= 2:
        raise ValueError("O timeout deve estar entre 0 e 2 segundos.")

    ports = tuple(ports)
    if any(isinstance(port, bool) or not isinstance(port, int) or not 1 <= port <= 65535 for port in ports):
        raise ValueError("Cada porta deve ser um inteiro entre 1 e 65535.")

    results = []
    for port in ports:
        try:
            with socket_factory(socket.AF_INET, socket.SOCK_STREAM) as connection:
                connection.settimeout(timeout)
                result = connection.connect_ex((TARGET_IP, port))
        except OSError:
            results.append(PortResult(port, "unconfirmed"))
            continue

        if result == 0:
            state = "open"
        elif result == errno.ECONNREFUSED:
            state = "closed"
        else:
            state = "unconfirmed"
        results.append(PortResult(port, state))

    return results


def _parse_ports(value):
    try:
        ports = tuple(int(item.strip()) for item in value.split(","))
    except ValueError as error:
        raise argparse.ArgumentTypeError("Informe portas como uma lista separada por vírgulas.") from error
    if not ports or any(not 1 <= port <= 65535 for port in ports):
        raise argparse.ArgumentTypeError("As portas devem estar entre 1 e 65535.")
    return ports


def main():
    parser = argparse.ArgumentParser(
        description="Verifica portas TCP somente no próprio computador (127.0.0.1)."
    )
    parser.add_argument(
        "--ports",
        type=_parse_ports,
        default=COMMON_PORTS,
        help="Portas TCP separadas por vírgulas (padrão: portas comuns).",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=0.3,
        help="Tempo máximo por porta, entre 0 e 2 segundos (padrão: 0.3).",
    )
    args = parser.parse_args()

    try:
        results = scan_localhost(args.ports, timeout=args.timeout)
    except ValueError as error:
        parser.error(str(error))

    print(f"Alvo fixo: {TARGET_IP} (somente este computador)")
    print("PORT/TCP  ESTADO")
    for result in results:
        print(f"{result.port:<9} {result.state}")


if __name__ == "__main__":
    main()
