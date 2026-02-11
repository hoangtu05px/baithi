from netmiko import ConnectHandler
from datetime import datetime

USERNAME = "cisco"
PASSWORD = "cisco"


ROUTERS = [
    "192.168.143.10",
    "192.168.143.11"
]

SWITCHES = [
    "10.10.13.10",
    "10.10.14.10"
]


def print_banner(text):
    print("\n" + "=" * 60)
    print(text.center(60))
    print("=" * 60)


def open_connection(ip):
    return ConnectHandler(
        device_type="cisco_ios_telnet",
        host=ip,
        username=USERNAME,
        password=PASSWORD
    )


def push_ospf(conn):
    cmds = [
        "router ospf 1",
        "network 0.0.0.0 255.255.255.255 area 0"
    ]
    conn.send_config_set(cmds)


def push_vlans(conn):
    cmds = []
    for vid in range(10, 21):
        cmds.append(f"vlan {vid}")
        cmds.append(f"name VLAN_{vid}")
    conn.send_config_set(cmds)


def run_task(device_list, task_func, title):
    print_banner(title)

    for ip in device_list:
        print(f"[CONNECT] {ip}")

        try:
            session = open_connection(ip)
            print("  Status : Connected")

            task_func(session)

            session.disconnect()
            print("  Status : Done\n")

        except Exception as e:
            print(f"  ERROR  : {e}\n")


def main():
    print_banner("NETWORK AUTOMATION SCRIPT START")
    print("Time:", datetime.now())

    run_task(ROUTERS, push_ospf, "CONFIGURING OSPF ON ROUTERS")
    run_task(SWITCHES, push_vlans, "CREATING VLAN 10-20 ON SWITCHES")

    print_banner("SCRIPT FINISHED")


if __name__ == "__main__":
    main()
